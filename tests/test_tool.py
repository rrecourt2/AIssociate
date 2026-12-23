"""The tool, run on the made-up deal in examples/cedar-foods."""
import contextlib
import io
import json
import os
import shutil
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, ROOT)

from aissociate import assess, files, framework, pages, store  # noqa: E402
from aissociate.__main__ import fact_lines, main, plain, show_memo  # noqa: E402

EXAMPLE = os.path.join(ROOT, "examples", "cedar-foods")
STATUS_AFTER_ADJUST = ("Checks: 25 answered, 238 open, 3 not applicable, 194 awaiting an earlier answer (47 of them mitigation checks), "
                       "59 awaiting a named entity, 10 deferred.")  # Cedar Foods after its adjustment
MAX_STATUS_WORDS = 1600  # what status prints on this example, which each conversation starts from. Proposed, for the owner to confirm


def run(*args):
    """Run a command. Returns its exit code and what it printed."""
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = main([str(arg) for arg in args])
    files.WRITTEN.clear()
    return code, out.getvalue()


class Deal(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.deal = tempfile.mkdtemp()
        run("start", cls.deal, "--name", "Cedar Foods", "--institution", os.path.join(ROOT, "examples", "institution.example.json"))
        shutil.copytree(os.path.join(EXAMPLE, "documents"), os.path.join(cls.deal, "Sources"), dirs_exist_ok=True)
        for name in ("1-teaser", "2-annual-report", "3-call"):
            run("add", cls.deal, os.path.join(EXAMPLE, "changes", name + ".json"))
        run("adjust", cls.deal, os.path.join(EXAMPLE, "changes", "4-adjust.json"))
        run("pages", cls.deal)
        cls.page = os.path.join(cls.deal, "Wiki", "cedar-foods-ltd.md")
        shutil.copytree(os.path.join(EXAMPLE, "wiki"), os.path.join(cls.deal, "Wiki"), dirs_exist_ok=True)
        run("pages", cls.deal)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.deal)

    def memory(self):
        return files.read_json(self.deal, files.MEMORY)

    def rows(self, memory=None):
        found = assess.assess(memory or self.memory(), framework.effective(self.deal))
        return {(row["check"], row["for"]): row for row in found}

    def copy(self):
        """A copy of the deal folder, for a test that records something."""
        path = os.path.join(tempfile.mkdtemp(), "deal")
        shutil.copytree(self.deal, path)
        self.addCleanup(shutil.rmtree, os.path.dirname(path))
        return path

    def handed(self, data):
        """A JSON file to hand to a command."""
        path = os.path.join(self.deal, "handed.json")
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f)
        return path

    def test_three_folders(self):
        self.assertEqual(sorted(set(os.listdir(self.deal)) - {"handed.json"}), ["Output", "Sources", "Wiki"])
        self.assertEqual(sorted(os.listdir(os.path.join(self.deal, "Wiki"))), [
            "cedar-foods-ltd.md", "checks.md", "index.md", "overview.md", "record", "second-uht-line.md", "sources.md", "timeline.md", "wiki.html"])
        self.assertEqual(self.memory()["sources"]["S-002"]["fingerprint"], files.fingerprint(self.deal, "Sources/Cedar Foods annual report 2025 extract.md"))

    def test_a_new_document_is_listed_until_it_is_a_source(self):
        deal = self.copy()
        for path in ("Sources/Data room/Scan.pdf", "Wiki/record/text/Scan.txt", "Sources/.DS_Store"):  # also in a folder of the client's own, and the text of a scan
            files.write(deal, path, "a document")
        said = run("status", deal)[1]
        self.assertIn("New in Sources, not yet recorded (2)\n- Sources/Data room/Scan.pdf\n- Wiki/record/text/Scan.txt", said)
        scan = {"title": "Scan", "kind": "business_plan", "where": "Sources/Data room/Scan.pdf", "extract": "Wiki/record/text/Scan.txt"}
        self.assertEqual(run("add", deal, self.handed({"sources": [scan]}))[0], 0)
        self.assertIn("New in Sources, not yet recorded (0)", run("status", deal)[1])
        run("add", deal, self.handed({"sources": [{"id": "S-001", "where": scan["where"]}]}))  # the original came later
        self.assertEqual(files.read_json(deal, files.MEMORY)["sources"]["S-001"]["fingerprint"], files.fingerprint(deal, scan["where"]))
        files.write(deal, scan["where"], "another document")
        self.assertIn("S-001: Sources/Data room/Scan.pdf changed since it was recorded", run("check", deal)[1])

    def test_an_older_folder_is_moved_by_upgrade(self):
        deal = self.copy()
        old = {"Wiki/overview.md": "Internal/wiki/deal/deal.md", "Wiki/cedar-foods-ltd.md": "Internal/wiki/parties/cedar-foods-ltd.md",
               "Wiki/second-uht-line.md": "Internal/wiki/assets/second-uht-line.md", "Wiki/record/record.json": "Internal/memory/memory.json",
               "Sources/2026-11-12 CFO call.md": "Internal/sources/2026-11-12 CFO call.md",
               **{f"Wiki/record/{name}.json": f"Internal/standard/{name}.json" for name in ("base", "institution", "deal")},
               **{f"Sources/Cedar Foods {name}.md": f"Client folder/Cedar Foods {name}.md" for name in ("teaser", "annual report 2025 extract")}}
        memory = json.loads(files.read(deal, files.MEMORY))
        for source in memory["sources"].values():
            source["where"] = old[source["where"]]
        store.record(memory, "test", "As an earlier version kept it")
        files.write_json(deal, files.MEMORY, memory)
        for now, before in old.items():
            files.move(deal, now, before)
        shutil.rmtree(os.path.join(deal, "Wiki"))
        shutil.rmtree(os.path.join(deal, "Sources"))
        line = files.read(deal, "Internal/wiki/assets/second-uht-line.md")
        files.write(deal, "Internal/wiki/assets/second-uht-line.md", line.replace("(cedar-foods-ltd.md)", "(../parties/cedar-foods-ltd.md)"))
        files.write(deal, "Internal/wiki/deal/deal.md", "---\ntitle: Cedar Foods\nabout: DEAL\n---\n\nSee [the line](../assets/second-uht-line.md#the-plan), [the history]"
                    "(../context/history.md), [the teaser](../../../Client%20folder/Cedar%20Foods%20teaser.md) and [every document](../../../Client%20folder/index.md) [F-008].\n")
        files.write(deal, "Internal/wiki/context/history.md", "---\ntitle: History\nabout: P-001\n---\n\nSee [the company](../parties/cedar-foods-ltd.md) [F-008].\n")
        files.write(deal, "Internal/wiki/people/second-uht-line.md", "---\ntitle: The builders\nabout: J-001\n---\n\nSee [the history](../context/history.md) [F-018].\n")
        files.write(deal, "Internal/wiki/index.md", "written by the tool")
        files.write(deal, "Internal/sources/Cedar Foods teaser.md", "Our note, under the name of a document of the client's")
        files.write(deal, "Internal/outputs/sent/FP v1.md", "See [the line](../../wiki/assets/second-uht-line.md).\n")
        files.write(deal, "Internal/sources/scans/Cedar Foods teaser", "a file without an ending, in a folder of its own")
        files.write(deal, "Inbox/Cedar Foods teaser.md", "a third of that name, not yet filed")
        files.write(deal, "Internal/our plan.txt", "a file that the tool does not know")
        self.assertIn("made by an earlier version of the tool. Run: upgrade", run("status", deal)[1])
        self.assertIn("already holds a deal", run("start", deal, "--name", "Again")[1])
        files.move(deal, "Internal/standard/base.json", "elsewhere.json")  # a copy that left the framework behind
        self.assertIn("holds no base.json beside its record", run("upgrade", deal)[1])
        self.assertTrue(files.read(deal, "Internal/memory/memory.json"))  # and nothing was moved
        files.move(deal, "elsewhere.json", "Internal/standard/base.json")
        self.assertIn("Moved 16 files to Sources, Wiki and Output, and repointed the links and the sources. The tool deletes nothing. These it does "
                      "not know, and they are where they were: Internal/our plan.txt. Move them, and then remove what is left of", run("upgrade", deal)[1])
        self.assertIn("See [the line](second-uht-line.md#the-plan), [the history](history.md), [the teaser](../Sources/Cedar%20Foods%20teaser.md) and "
                      "[every document](sources.md) [F-008].", files.read(deal, "Wiki/overview.md"))
        self.assertIn("[the line](../../Wiki/second-uht-line.md)", files.read(deal, "Output/sent/FP v1.md"))
        self.assertIn("See [the history](history.md)", files.read(deal, "Wiki/second-uht-line-people.md"))  # the name was taken
        self.assertEqual([path for path in files.listing(deal, "Sources") if "teaser" in path], [  # the client's document keeps its name
            "Sources/Cedar Foods teaser-inbox.md", "Sources/Cedar Foods teaser-sources.md", "Sources/Cedar Foods teaser.md", "Sources/scans/Cedar Foods teaser"])
        self.assertIn("Our note", files.read(deal, "Sources/Cedar Foods teaser-sources.md"))
        self.assertEqual(pages.about(files.read(deal, "Wiki/history.md")), [])  # a page on one of the old shelves was nobody's own
        self.assertEqual(files.read_json(deal, files.MEMORY)["sources"]["S-001"]["where"], "Sources/Cedar Foods teaser.md")
        self.assertEqual(run("check", deal)[1], "- Wiki/second-uht-line-people.md: no other page links to it\n")
        self.assertEqual(files.listing(deal, "Internal"), ["Internal/our plan.txt", "Internal/wiki/index.md"])  # the tool deletes nothing, also not what it wrote
        shutil.rmtree(os.path.join(deal, "Sources"))  # a copy without the documents
        self.assertIn("- Not in this copy of the folder, so not checked, and a quotation only where its text is here: S-001, S-002, S-003\n", run("check", deal)[1])

    def test_a_detail_stands_under_its_page(self):
        deal = self.copy()
        for name, part in (("history", ""), ("the-drought", "history.md"), ("working-notes", ""), ("a-loop", "another-loop"), ("another-loop", "a-loop")):
            files.write(deal, f"Wiki/{name}.md", f"---\ntitle: {name}\nabout:\npart_of: {part}\n---\n\nA line [F-008].\n")
        run("pages", deal)
        listed = [line.split("](")[0] for line in files.read(deal, "Wiki/index.md").splitlines() if line.lstrip().startswith("- [")]
        self.assertEqual(listed[:8], ["- [Cedar Foods", "- [history", "  - [the-drought", "- [Cedar Foods Ltd", "- [Second UHT line", "- [working-notes",
                                      "- [a-loop", "- [another-loop"])

    def test_the_overview_is_the_page_of_the_client_too(self):
        deal = self.copy()
        for name in ("overview", "cedar-foods-ltd"):
            os.remove(os.path.join(deal, "Wiki", name + ".md"))
        self.assertIn("Created 1 page for you to write: Wiki/overview.md", run("pages", deal)[1])
        self.assertEqual(pages.about(files.read(deal, "Wiki/overview.md")), ["DEAL", "P-001"])

    def test_one_page_for_one_entity(self):
        deal = self.copy()
        files.write(deal, "Wiki/another.md", "---\ntitle: Another\nabout: P-001\n---\n\nA line [F-008].\n")
        self.assertIn("Wiki/another.md and Wiki/cedar-foods-ltd.md both say that they are the page of P-001", run("check", deal)[1])

    def test_roles_come_from_links(self):
        held = assess.roles(self.memory(), framework.effective(self.deal))
        self.assertEqual(held, {"P-001": {"borrower"}, "P-002": {"guarantor"}, "P-003": {"customer"}, "J-001": {"financed_project"}})

    def test_who_is_asked(self):
        memory, fw = self.memory(), framework.effective(self.deal)
        memory["entities"].update({"G-001": {"kind": "group", "name": "Cedar Group"}, "N-001": {"kind": "person", "name": "A. Owner"}})
        links = (("P-001", "member_of", "G-001"), ("L-001", "relies_on", "G-001"), ("N-001", "owns", "P-001"),
                 ("N-001", "guarantees", "P-001"))  # the last is a guarantee of existing debt, not of the loan under review
        for n, (start, kind, end) in enumerate(links):
            memory["relationships"][f"R-10{n}"] = {"from": start, "type": kind, "to": end, "state": "confirmed"}
        self.assertEqual(assess.roles(memory, fw)["N-001"], {"shareholder"})
        rows = self.rows(memory)
        asked = {name: {target for check, target in rows if check == name} for name in
                 ("OBS_REV_004", "OBS_BOARD_001", "OBS_SANC_001", "OBS_BO_002", "OBS_GUARANTEE_KIND_001")}
        self.assertEqual(asked["OBS_REV_004"], {"G-001"})  # the business is examined once, on the group
        self.assertEqual(asked["OBS_BOARD_001"], {"P-001"})  # the board is that of the company, not of the group
        memory["relationships"]["R-001"]["state"] = "ended"  # a member of the group is asked as a legal entity, borrower or not
        self.assertIn(("OBS_BOARD_001", "P-001"), self.rows(memory))
        memory["relationships"]["R-001"]["state"] = "confirmed"
        self.assertIn("N-001", asked["OBS_SANC_001"])  # a person is asked what fits a person
        self.assertNotIn("N-001", asked["OBS_BO_002"])  # and not who owns it
        self.assertEqual(asked["OBS_GUARANTEE_KIND_001"], {"R-002"})  # only the guarantee of the loan is examined
        self.assertIn("F-008 answers OBS_REV_001 for P-001, which is not asked that check", assess.stray(memory, fw, rows.values()))
        memory["entities"]["A-001"] = {"kind": "asset", "name": "Nakuru plant"}
        memory["relationships"]["R-200"] = {"from": "P-001", "type": "owns", "to": "A-001", "state": "confirmed"}
        self.assertNotIn("shareholder", assess.roles(memory, fw)["P-001"])  # owning a plant makes nobody a shareholder
        memory["entities"]["A-002"] = {"kind": "asset", "name": "Filling line 1"}
        memory["relationships"]["R-201"] = {"from": "A-002", "type": "part_of", "to": "A-001", "state": "confirmed"}
        self.assertEqual({target for check, target in self.rows(memory) if check == "OBS_ASSET_007"}, {"A-001"})  # not its part
        memory["entities"]["P-009"] = {"kind": "party", "name": "Cedar Foods Ltd"}  # another company of the same name is another
        self.assertEqual((pages.name_of("P-001", memory), pages.name_of("P-003", memory)),  # subject, and each shows its ID
                         ("Cedar Foods Ltd (P-001)", "Bluegate Supermarkets"))
        memory["entities"]["P-009"]["state"] = "ended"  # also once one of the two has ended
        self.assertEqual(pages.name_of("P-009", memory), "Cedar Foods Ltd (P-009)")
        del memory["entities"]["P-009"]
        memory["entities"]["N-001"]["state"] = "ended"  # a subject that has ended holds no role and is asked nothing
        self.assertNotIn("N-001", assess.roles(memory, fw))
        self.assertNotIn("N-001", {target for _, target in self.rows(memory)})
        fw["relationship_types"][0]["counts_for"], fw["entity_kinds"][0]["asked_only"] = ["loan"], ["CAS_NOTHING_001"]
        fw["checks"]["OBS_FX_008"]["follow_up_test_ids"] = ["OBS_REV_001"]  # and a signal that names a test of another indicator
        self.assertEqual(len(framework.problems(fw)), 3)  # the build refuses a kind or an indicator that does not exist
        fw["checks"]["OBS_FX_008"]["follow_up_test_ids"] = ["OBS_FX_009"]
        fw["checks"]["OBS_FX_009"]["when"] = [{"check": "OBS_FX_001", "is": True}]  # a test that does not open on its signal could
        del fw["by_id"]["CAS_FX_001"]["basis"]  # hide it; and a type comes with a basis
        fw["by_id"]["CAS_COST_001"]["checks"] = []  # and with a test of the statement
        self.assertEqual(len(framework.problems(fw)), 5)

    def test_add_says_what_it_made_and_an_answer_can_be_withdrawn(self):
        deal = self.copy()
        answer = {"check": "OBS_FX_002", "value": 40}  # asked only when there is revenue in a foreign currency
        fact = {"ref": "hedge", "about": "P-001", "statement": "A fact with an answer nobody asked for.", "source": "S-003"}
        worked = {"about": "P-001", "statement": "A figure worked out from (@hedge) and F-005.", "source": "S-003"}
        _, said = run("add", deal, self.handed({"recorded_information": [dict(fact, answers=[answer]), worked]}))
        self.assertIn("@hedge -> F-020", said)
        self.assertEqual(files.read_json(deal, files.MEMORY)["recorded_information"]["F-021"]["statement"], "A figure worked out from (F-020) and F-005.")
        self.assertIn("- F-021: names F-005, which is outdated (replaced by F-008)", run("check", deal)[1])
        self.assertIn("Note: F-020 answers OBS_FX_002 for P-001, where that check is not applicable.", said)
        self.assertIn("**Review required:** Currency risk", run("status", deal)[1])  # the annual report came in after F-007
        run("add", deal, self.handed({"recorded_information": [{"id": "F-007", "answers": [{"check": "OBS_FX_008", "value": True}]}]}))
        self.assertNotIn("**Review required:** Currency risk", run("status", deal)[1])  # the same answer, sent again, counts as given now
        run("add", deal, self.handed({"recorded_information": [{"id": "F-020", "answers": []}]}))
        memory = files.read_json(deal, files.MEMORY)
        self.assertEqual((memory["recorded_information"]["F-020"]["answers"], memory["log"][-1]["changed"]), ([], {"F-020": {"answers": [answer], "rev": 6}}))
        self.assertIn("Pages that cite a record this set changed, to read again: Wiki/cedar-foods-ltd.md, Wiki/overview.md",
                      run("add", deal, self.handed({"recorded_information": [{"id": "F-008", "place": "page 12"}]}))[1])
        change = self.handed({"recorded_information": [{"id": "F-014", "answers": [], "quote": "Bluegate pays within 54 days."}]})
        said = run("add", deal, change, "--try")[1]  # a trial run tests the quotations of the set before anything is written
        self.assertIn("Note: F-014: its quotation is not in the text of S-003", said)
        self.assertTrue("-1 answered" in said and "+1 open" in said)  # what the set did to the checks
        run("add", deal, change)
        self.assertIn("- F-014: its quotation is not in the text of S-003", run("check", deal)[1])
        self.assertEqual(run("check", deal, "Wiki/overview.md")[1], "No problems found.\n")  # one page only
        self.assertEqual(plain("| **Revenue** | 4,060 |"), "revenue 4,060")  # compared without marks, bars or capitals
        self.assertEqual(plain("noise <\nRevenue <b>4,060</b> > 3,720"), "noise < revenue 4,060 > 3,720")  # a stray < takes nothing
        self.assertEqual(plain("Te\u0302\u0301t"), plain("T\u1ebft"))  # an accented letter, however the text spells it
        run("add", deal, self.handed({"decisions": [{"decision": "Kept.", "reason": "Small.", "about": "P-003", "rests_on": ["F-014"]}]}))
        run("pages", deal)  # a record that no page cites is in the view all the same, unless it is history
        self.assertIn('"D-003"', files.read(deal, "Wiki/wiki.html"))
        run("adjust", deal, self.handed({"do": "change", "target": "OBS_MARKET_001", "set": {"matters": "Milk is the market."},
                                         "reason": "The decision turns on it."}))  # what matters for this deal comes first
        run("adjust", deal, self.handed({"do": "change", "target": "OBS_ENV_002", "set": {"matters": "The plant is by a river."},
                                         "reason": "Asked of two."}))
        run("pages", deal)
        checks = files.read(deal, "Wiki/checks.md")
        self.assertLess(checks.index("## What matters most"), checks.index("`OBS_MARKET_001` *Milk is the market.*"))
        self.assertEqual(checks.split("## What matters most")[1].split("\n## ")[0].count("`OBS_ENV_002`"), 1)  # one row for two
        self.assertIn("| [Cedar Foods Ltd](cedar-foods-ltd.md): open; [Second UHT line](second-uht-line.md): open |", checks)
        self.assertIn("- OBS_ENV_002: The plant is by a river. Open for Cedar Foods Ltd, Second UHT line.\n",
                      run("status", deal)[1].split("### What matters most (2)")[1].split("### Checks to answer")[0])
        self.assertIn("[OBS_MARKET_001:", run("status", deal)[1].split("### Checks to answer or strengthen")[1].splitlines()[1])
        for name, cites in (("a-plain", "S-001"), ("b-matters", "F-007")):  # F-007 answers a check against its claim
            files.write(deal, f"Wiki/{name}.md", f"---\ntitle: {name}\nabout:\n---\n\n# {name}\n\nA line [{cites}].\n")
        run("pages", deal)  # the page that cites what matters comes before the one that does not
        contents = files.read(deal, "Wiki/index.md")
        self.assertLess(contents.index("b-matters"), contents.index("a-plain"))
        rows = {"defaults": {"recorded_information": {"source": "S-002", "about": "P-001", "information_origin": "document"}},  # the rows of one table
                "recorded_information": [{"statement": "Row one."}, {"statement": "Row two.", "about": "J-001"}]}
        run("add", deal, self.handed(rows))
        facts = files.read_json(deal, files.MEMORY)["recorded_information"]
        self.assertEqual([(facts[fid]["source"], facts[fid]["about"]) for fid in sorted(facts)[-2:]], [("S-002", "P-001"), ("S-002", "J-001")])
        self.assertIn("defaults: give, for a table", run("add", deal, self.handed({"defaults": {"fact": {}}}))[1])
        run("add", deal, self.handed({"entities": [{"id": "P-001", "short": "Cedar"}]}))  # a short name keeps the lines short
        said = run("status", deal, "--for", "P-001")[1]
        self.assertTrue("- P-001 Cedar Foods Ltd (Cedar): party" in said and "- R-001 Cedar borrows EUR 12m senior loan" in said)

    def test_upgrade_brings_the_standard_of_the_tool(self):
        deal, newer = self.copy(), files.packaged_framework()
        before, newer["version"] = newer["version"], "9.9.9"
        newer["assessment_topics"] = [ind for ind in newer["assessment_topics"] if ind["id"] != "CAS_COST_001"]
        for check in [check for ind in newer["assessment_topics"] for check in ind["checks"] if check["id"] == "OBS_REV_003"]:
            check["note"] = "Half is a guide."
        with mock.patch.object(files, "packaged_framework", return_value=newer):
            _, said = run("upgrade", deal)
        self.assertIn("- F-012: OBS_COST_004", said)  # the answer stays in the fact and no longer counts
        self.assertIn("Checks that are gone: OBS_COST_001 (CAS_COST_001)", said)  # and what the new standard changed is listed
        self.assertIn("Checks that changed: OBS_REV_003 (CAS_REVENUE_001, note).", said)  # with the fields to read again
        self.assertNotIn("The deal holds answers to these changed checks", said)  # none of them is answered here
        memory = files.read_json(deal, files.MEMORY)
        self.assertEqual((memory["deal"]["framework"], memory["log"][-1]["changed"]), ("9.9.9", {"DEAL": {"framework": before}}))
        self.assertEqual(store.verify(memory), [])

    def test_the_views(self):
        self.assertLessEqual(len(run("status", self.deal)[1].split()), MAX_STATUS_WORDS)  # the summary stays short
        _, said = run("status", self.deal, "--for", "L-001", "--all")
        self.assertIn("- L-001 EUR 12m senior loan: facility, the loan under review", said)
        self.assertIn("- R-002 the party not yet named (P-002) guarantees EUR 12m senior loan (proposed)", said)
        self.assertNotIn("Bluegate", said)  # only the loan and the links that touch it
        self.assertIn("[DEAL_MILK_PRICE_001: yes/no]", run("status", self.deal, "--for", "P-001", "--all")[1])
        topics = run("show", self.deal, "assessments")[1]  # favourable tests on reports only: the status stays not yet tested
        self.assertIn("- Key customer (Cedar Foods Ltd sells_to Bluegate Supermarkets): supporting evidence needed; tests answered 1 of", topics)
        self.assertIn("answers on reports only 1 [CAS_OFFTAKER_CREDIT_001]", topics)
        self.assertIn("- Profitability (Cedar Foods Ltd): adverse finding, assumption contradicted; tests answered 1 of 3", topics)
        self.assertEqual(run("show", self.deal, "claims")[1], "Refused: claims is now assessments: show <deal> assessments\n")
        self.assertEqual(run("show", self.deal, "facts", "R-003")[1], "Refused: facts is now information: show <deal> information\n")
        self.assertEqual(run("show", self.deal, "information", "R-003")[1].strip(), "- F-014 about R-003: The CFO said Bluegate pays "
                         "within 45 days. (S-003; as of 2026-11-12; client; answers OBS_OFFTAKER_004: yes)")
        self.assertIn("- F-005 (outdated) about", run("show", self.deal, "information", "F-005", "S-002")[1])  # named, so it shows
        self.assertNotIn("F-005", run("show", self.deal, "information")[1])
        dated = run("show", self.deal, "dated", "revenue")[1]  # the dated facts with the word, in the order of their date
        self.assertTrue(dated.startswith("- 2025-12-31 F-008 about P-001: Revenue was") and "F-005" not in dated)
        self.assertEqual([line[2:12] for line in run("show", self.deal, "dated")[1].splitlines()][-1], "2026-11-12")
        long = {"recorded_information": {"F-1": {"state": "current", "about": "P-001", "statement": "x" * 400, "source": "S-001"}}}
        self.assertIn("x" * 300 + " ...", fact_lines(long, [])[0])  # a long statement is cut in the list of all facts
        self.assertIn("x" * 400, fact_lines(long, ["P-001"])[0])  # and whole for the facts about one subject
        self.assertIn("x" * 400, fact_lines(long, ["F-1"])[0])  # and given in full when the fact is named
        self.assertIn('quote: "Revenue was KES 4,060m (2024: KES 3,720m)."', run("show", self.deal, "information", "F-008")[1])
        self.assertIn("- OBS_REV_001: Does the party earn revenue from sales today? [yes/no]",  # an indicator lists its checks
                      run("show", self.deal, "CAS_REVENUE_001")[1])
        said = run("status", self.deal, "--for", "es_impact", "--all")[1]  # one pillar, and one line for a check asked of two
        self.assertIn("Only what concerns Environmental, social and impact (es_impact).", said)
        self.assertIn("(Cedar Foods Ltd; Second UHT line; ideally by", said)
        self.assertEqual(run("show", self.deal, "F-008", "F-011")[1].count("\n- F-0") + 1, 2)  # two facts by their IDs
        self.assertIn("- OBS_GROUP_011:", run("show", self.deal, "own account")[1])  # a search also finds a check
        self.assertIn("- D-002: Cedar is to propose", run("show", self.deal, "decisions")[1])  # every record of one kind
        self.assertEqual(len(run("show", self.deal, "sample")[1].splitlines()), 10)  # ten facts to compare with their pages
        self.assertEqual(run("show", self.deal, "uncited")[1], "## S-001 Teaser (2)\n- F-003: Cedar Foods is a dairy processor: an "
                         "operating ...\n- F-004: Country\n\nEntries that no page cites: 2, from 1 source.\n")  # F-004 only in the key values, which the tool writes
        self.assertIn("Entries that no page cites: 2. List them with: show <deal> uncited", run("status", self.deal)[1])
        self.assertIn("The deal folder comes right after the command", run("show", "information", self.deal)[1])
        kinds = run("show", self.deal, "kinds")[1]
        self.assertIn("- call: Call or meeting. ", kinds)
        self.assertIn("Gives the role guarantor to its 'from' end. It counts only when it points at a facility.", kinds)

    def test_the_text_of_a_source_by_its_pages(self):
        deal = self.copy()
        files.write(deal, "Wiki/record/text/scan.txt", "Cover\n===== page 1 =====\nRevenue 4,060\n"
                    "===== PDF page 2 of 3 =====\nBorrowings 1,300\n\fRevenue by region\n")
        run("add", deal, self.handed({"sources": [{"title": "Scan", "kind": "other", "extract": "Wiki/record/text/scan.txt"}]}))
        self.assertEqual(run("show", deal, "text", "S-004")[1], "The lines on each page of Wiki/record/text/scan.txt: "
                         "page 1, 3; page 2, 1; page 3, 1.\n")  # a form feed starts the next page too
        self.assertEqual(run("show", deal, "text", "S-004", "2")[1], "Borrowings 1,300\n")
        self.assertEqual(run("show", deal, "text", "S-004", "page", "2")[1], "Borrowings 1,300\n")
        self.assertEqual(run("show", deal, "text", "S-004", "revenue")[1], "- page 1: Revenue 4,060\n- page 3: Revenue by region\n")
        run("add", deal, self.handed({"sources": [{"id": "S-004", "page_offset": 1}]}))  # the pages are printed one lower than the PDF's
        self.assertEqual(run("show", deal, "text", "S-004", "printed", "1")[1], "Borrowings 1,300\n")
        self.assertEqual(run("show", deal, "text", "S-004", "borrowings")[1], "- page 2 (printed 1): Borrowings 1,300\n")
        facts = [{"ref": name, "about": "P-001", "statement": "Borrowings were KES 1,300m.", "source": "S-004", "quote": quote, "place": place}
                 for name, place, quote in (("right", "page 1", "Borrowings 1,300"), ("wrong", "page 2", "Borrowings 1,300"),
                                            ("file", "PDF p.2", "Borrowings 1,300"), ("both", "Pages 1 and 2", "Revenue by region"),
                                            ("over", "page 1", "Borrowings 1,300 Revenue by region"))]
        said = run("add", deal, self.handed({"recorded_information": facts}), "--try")[1]  # a place gives the printed page: one of these does not
        self.assertEqual(said.count("its place names page"), 1)
        self.assertIn("Note: F-021: its place names page 2, and the text of S-004 has its quotation on page 2, which is printed as 1. "
                      "A place gives the printed page, or the page of the file as in PDF p. 4.\n", said)
        self.assertNotIn("is not in the text", said)  # a quotation may run over the mark of a page
        self.assertIn("- page 2 (printed 1): Borrowings 1,300", run("show", deal, "text", "ALL", "1,300")[1])
        self.assertNotIn("has no page", run("show", deal, "text", "all", "2")[1])  # a number after all is a word to search for
        every = run("show", deal, "text", "all", "borrowings")[1]  # the same words in every text: before saying that no document has them
        self.assertIn("## S-004 Scan\n- page 2 (printed 1): Borrowings 1,300\n", every)
        self.assertIn("## S-002 Annual report 2025\n- page 1: Note 18, borrowings.", every)
        self.assertIn("## S-001 Teaser\nNothing found.\n", every)
        self.assertTrue(run("show", deal, "text", "S-002", "4,060")[1].startswith("- page 1: Note 5, revenue."))  # an original in .md
        files.write(deal, "Wiki/record/text/scan.txt", "===== page 2 =====\n[read from the page]\n| Cash | 512 |\n[end]\n")
        run("add", deal, self.handed({"recorded_information": [{"about": "P-001", "statement": "Cash was KES 512m.", "source": "S-004",
                                                 "quote": "Cash 512", "place": "page 2"}]}))
        self.assertIn("### Quotations to compare with the page (1)\n- F-020, from S-004, page 2\n", run("status", deal)[1])

    def test_a_closed_pipe_is_not_a_refusal(self):
        class Closed(io.StringIO):
            def write(self, text):
                raise BrokenPipeError

        with contextlib.redirect_stdout(Closed()):
            self.assertEqual(main(["show", self.deal, "log"]), 0)

    def test_a_replaced_fact_stays(self):
        fact = self.memory()["recorded_information"]["F-005"]
        self.assertEqual((fact["state"], fact["replaced_by"]), ("outdated", "F-008"))

    def test_where_checks_stand(self):
        rows = self.rows()
        major = rows["OBS_BUYER_CONC_001", "P-001"]  # a question: it opens the topic and tests nothing
        self.assertEqual((major["state"], major["evidence"], "against" in major), ("answered", "best", False))
        margin = rows["OBS_COST_004", "P-001"]  # a test: the CFO said on a call that the margin fell
        self.assertEqual((margin["against"], margin["evidence"]), (True, "stated"))
        self.assertEqual(margin["flags"], [])  # an adverse answer is believed whatever it rests on
        self.assertEqual(rows["OBS_INPUT_001", "P-001"]["flags"], ["limited_evidence"])  # said on a call, and the stage is past screening
        self.assertEqual(rows["OBS_FX_002", "P-001"]["state"], "not_applicable")  # asked only when there is foreign revenue
        self.assertEqual(rows["OBS_REV_004", "P-001"]["state"], "open")
        self.assertEqual(rows["OBS_DEBT_001", "P-002"]["state"], "awaiting_entity")  # the guarantor is not named yet
        self.assertEqual(rows["OBS_DEBT_001", "P-001"]["state"], "answered")  # the same check, for the borrower who is named
        self.assertEqual(rows["OBS_DEBT_MIT_001", "P-001"]["state"], "awaiting_applicability")  # a mitigation check waits for a test
        self.assertEqual(rows["OBS_DEBT_MIT_001", "P-002"]["state"], "awaiting_entity")  # with both causes, the name comes first
        paid = rows["OBS_OFFTAKER_004", "R-003"]  # a check on a relationship, answered in the customer's favour by the seller
        self.assertEqual((paid["state"], paid["against"], paid.get("reported_only")), ("answered", False, "client_statement"))
        self.assertEqual(pages.shown_state(paid), "answered, limited evidence, client statement only")
        memory = self.memory()  # the same answer, from a call but not in the client's own words: stated evidence only
        memory["recorded_information"]["F-014"]["information_origin"] = "third_party"
        self.assertEqual(self.rows(memory)["OBS_OFFTAKER_004", "R-003"]["reported_only"], "stated_evidence")
        self.assertEqual(rows["DEAL_MILK_PRICE_001", "P-001"]["state"], "open")  # the check this deal added
        self.assertNotIn(("OBS_FIC_001", "P-001"), rows)  # checks for banks do not apply
        self.assertIn(("OBS_AGRI_001", "P-001"), rows)  # checks for agribusiness do, because discovery said so
        self.assertEqual(rows["OBS_HEDGE_003", "P-001"]["action"], "D-002")  # a gap with an agreed action
        memory = self.memory()  # what was concluded from the best document is supporting evidence, not the best
        for fid in major["information_ids"]:
            memory["recorded_information"][fid]["information_origin"] = "inference"
        self.assertEqual(self.rows(memory)["OBS_BUYER_CONC_001", "P-001"]["evidence"], "supporting")
        memory = self.memory()  # a decision without an owner or a date settles a check, only for the subject it is about
        memory["decisions"]["D-900"] = {"decision": "Not examined.", "reason": "It carries little.", "covers": ["OBS_REV_004"]}
        self.assertEqual(self.rows(memory)["OBS_REV_004", "P-001"], rows["OBS_REV_004", "P-001"])  # about the deal: no effect here
        self.assertIn("D-900 covers OBS_REV_004 for DEAL, which is not asked that check: it is asked of P-001",  # and the tool says so
                      assess.stray(memory, framework.effective(self.deal), self.rows(memory).values()))
        memory["decisions"]["D-900"]["about"] = "P-001"
        self.assertEqual(self.rows(memory)["OBS_REV_004", "P-001"]["state"], "closed_by_decision")
        memory["decisions"]["D-900"]["covers"] = ["OBS_SANC_001"]  # a check the institution has locked is not settled this way
        self.assertEqual(self.rows(memory)["OBS_SANC_001", "P-001"], rows["OBS_SANC_001", "P-001"])
        memory = self.memory()  # a fact of a later date answers, and does not contest the earlier one
        memory["recorded_information"]["F-900"] = dict(memory["recorded_information"]["F-012"], as_of="2027-01-01", answers=[{"check": "OBS_COST_004", "value": False}])
        later = self.rows(memory)["OBS_COST_004", "P-001"]
        self.assertEqual((margin["value"], later["state"], later["value"]), (True, "answered", False))
        memory["recorded_information"]["F-901"] = dict(memory["recorded_information"]["F-007"], as_of="2027-01-01", answers=[{"check": "OBS_FX_008", "value": False}])
        self.assertEqual(self.rows(memory)["OBS_FX_009", "P-001"]["state"], "not_applicable")  # a condition goes by the latest answer too
        memory["recorded_information"]["F-901"]["as_of"] = "2019-12-31"  # F-007 has no date of its own: it is as of its source, the teaser of 2026
        self.assertEqual(self.rows(memory)["OBS_FX_008", "P-001"]["value"], True)
        memory = self.memory()  # a check that waits is not blocked: an answer to it counts, in whatever order the facts come
        self.assertEqual(rows["OBS_FX_INPUT_001", "P-001"]["state"], "awaiting_applicability")
        memory["recorded_information"]["F-900"] = dict(memory["recorded_information"]["F-013"], answers=[{"check": "OBS_FX_INPUT_001", "value": 30}])
        self.assertEqual(self.rows(memory)["OBS_FX_INPUT_001", "P-001"]["against"], True)
        memory = self.memory()
        memory["recorded_information"]["F-007"]["state"] = "outdated"  # without it no currency test goes against the assumption
        self.assertEqual(self.rows(memory)["OBS_HEDGE_003", "P-001"]["state"], "awaiting_applicability")
        memory["recorded_information"]["F-003"]["state"] = "outdated"  # without the kind of business, its checks wait for discovery
        self.assertEqual(self.rows(memory)["OBS_REV_004", "P-001"]["state"], "awaiting_applicability")

    def test_a_note_on_what_is_missing_answers_nothing(self):
        row, note = self.rows()["OBS_REV_004", "P-001"], "Missing: The annual report gives revenue for 2025 and 2024 only"
        self.assertEqual((row["state"], "F-008" in row["missing"]), ("open", True))  # the note of the example
        self.assertIn(note, files.read(self.deal, "Wiki/checks.md"))
        deal = self.copy()
        run("add", deal, self.handed({"recorded_information": [{"id": "F-008", "answers": [{"check": "OBS_REV_001", "value": True},
                                                                          {"check": "OBS_REV_004", "value": 9}]}]}))
        run("pages", deal)
        self.assertNotIn(note, files.read(deal, "Wiki/checks.md"))  # the answer takes its place
        run("adjust", deal, self.handed({"do": "note", "target": "OBS_REV_004", "for": "P-001", "by": "assistant",
                                         "reason": "The teaser gave a first figure (F-005)."}))  # a note that names a replaced fact
        self.assertNotIn("OBS_REV_004: names F-005", run("check", deal)[1])  # is not reported once its check is answered: it shows nowhere
        run("add", deal, self.handed({"recorded_information": [{"id": "F-008", "answers": [{"check": "OBS_REV_001", "value": True}]}]}))
        self.assertIn("- OBS_REV_004: names F-005, which is outdated (replaced by F-008)", run("check", deal)[1])
        run("add", deal, self.handed({"recorded_information": [{"id": "F-008", "add": {"answers": [{"check": "OBS_REV_004", "value": 9}]}}],
                                      "sources": [{"id": "S-002", "add": {"map": [{"at": "note 18", "topic": "debt", "gist": "All in shillings."}]}}]}))
        memory = files.read_json(deal, files.MEMORY)  # "add" adds to a list the record holds already, and sends nothing again
        self.assertEqual([answer["check"] for answer in memory["recorded_information"]["F-008"]["answers"]], ["OBS_REV_001", "OBS_REV_004"])
        self.assertEqual([entry["at"] for entry in memory["sources"]["S-002"]["map"]][-2:], ["note 18", "note 18"])
        self.assertIn("unknown field 'add'", run("add", deal, self.handed({"recorded_information": [{"id": "F-008", "add": {"statement": "More."}}]}))[1])
        both = {"recorded_information": [{"id": "F-008", "answers": [], "add": {"answers": [{"check": "OBS_REV_001", "value": True}]}}]}
        self.assertIn("unknown field 'add'", run("add", deal, self.handed(both))[1])  # a list sent whole and added to at once: refused

    def test_the_assessment_status_of_each_topic(self):
        memory, fw = self.memory(), framework.effective(self.deal)
        rows = assess.assess(memory, fw)

        def topics(rows, memory=memory):
            return {(topic["assessment_topic_id"], topic["for"]): topic for topic in assess.assess_topics(rows, memory, fw)}

        found = topics(rows)
        currency = found["CAS_FX_001", "P-001"]  # a loan in euros against revenue in shillings is a risk signal: an exposure,
        self.assertEqual((currency["assessment_status"], currency["against"], currency["risk_signals"], currency["actions"]),
                         ("not_yet_tested", [], ["OBS_FX_008"], ["D-002"]))  # and no test result
        self.assertEqual(currency["mitigation_checks"]["OBS_HEDGE_003"], "not known")
        for origin, signals, status in (("client", ["OBS_FX_008"], "not_yet_tested"), ("document", [], "no_adverse_findings_so_far")):
            memory["recorded_information"]["F-900"] = {"about": "P-001", "statement": "The cash flow carries the worst fall.", "source": "S-002",
                                        "information_origin": origin, "state": "current", "rev": 9, "answers": [{"check": "OBS_FX_009", "value": True}]}
            tested = topics(assess.assess(memory, fw))["CAS_FX_001", "P-001"]
            self.assertEqual((tested["risk_signals"], tested["assessment_status"]), (signals, status))  # the test it names settles it,
        del memory["recorded_information"]["F-900"]  # not a client statement
        for state in ("excluded", "closed_by_decision"):  # where the test it names is not asked,
            off = [dict(row, state=state) if row["check"] == "OBS_FX_009" else row for row in rows]
            self.assertEqual(topics(off)["CAS_FX_001", "P-001"]["against"], ["OBS_FX_008"])  # the answer is adverse, as that of any test
        parked = [dict(row, state="deferred") if row["check"] == "OBS_FX_009" else row for row in rows]  # but a test put off "not now"
        self.assertEqual(topics(parked)["CAS_FX_001", "P-001"]["risk_signals"], ["OBS_FX_008"])  # is still to be asked: the signal stays
        lines = pages.topic_lines([currency, found["CAS_COST_001", "P-001"]], memory, fw)  # an adverse finding comes first
        both = pages.topic_lines([dict(currency, risk_signals=["OBS_FX_008", "OBS_FX_INPUT_001"])], memory, fw)  # two signals: one line
        self.assertIn("- **Risk signals:** Currency risk (Cedar Foods Ltd). 2 answers go against their assumptions: [OBS_FX_008], "
                      "[OBS_FX_INPUT_001]. That shows exposures, not that the assumption fails. To test: ", both[0])
        self.assertEqual([line[4:line.index(":")] for line in lines[:3]],
                         ["Adverse finding, assumption contradicted", "Risk signal", "Review required"])
        self.assertEqual(found["CAS_OFFTAKER_CREDIT_001", "R-003"]["assessment_status"], "not_yet_tested")  # it rests on the seller's word
        self.assertEqual(pages.status_of(found["CAS_OFFTAKER_CREDIT_001", "R-003"], fw), "supporting evidence needed")  # shown so
        self.assertEqual(assess.view(found.values(), fw)["cash_flow"][0], 1)  # one adverse finding in that area: the margin fell
        for kind, basis, shown in (("necessary_condition", "observed", "condition not met"), ("outcome_target", "observed", "target not met"),
                                   ("resilience_assumption", "modelled", "downside test failed under its stated assumptions"), (None, None, "")):
            mine = dict(fw, by_id={**fw["by_id"], "CAS_COST_001": {**fw["by_id"]["CAS_COST_001"], "statement_type": kind, "basis": basis}})
            self.assertEqual(pages.status_of(found["CAS_COST_001", "P-001"], mine), "adverse finding" + f", {shown}" * bool(shown))
        memory["recorded_information"]["F-014"].update(source="S-002", information_origin="document")  # borne out by a document, with other tests open
        later = topics(assess.assess(memory, fw))
        self.assertEqual(later["CAS_OFFTAKER_CREDIT_001", "R-003"]["assessment_status"], "no_adverse_findings_so_far")
        memory["recorded_information"]["F-009"]["state"] = "disputed"  # two documents disagree on a question behind the topic
        later = topics(assess.assess(memory, fw))
        self.assertEqual(later["CAS_OFFTAKER_CREDIT_001", "R-003"]["assessment_status"], "conflicting_evidence")
        for flags, status in (([], "supported_by_available_evidence"), (["limited_evidence"], "no_adverse_findings_so_far")):
            every = [dict(row, state="answered", against=False, flags=flags, reported_only=None, evidence="best")
                     for row in rows if row["for"] == "R-003"]  # supported when no test is left to strengthen
            self.assertEqual({c["assessment_topic_id"]: c["assessment_status"] for c in assess.assess_topics(every, memory, fw)}[
                "CAS_OFFTAKER_CREDIT_001"], status)
        memory = self.memory()  # the accounts made the teaser's revenue more precise, with the same answer: that contradicts nothing

        def again():
            return topics(rows, memory)["CAS_FX_001", "P-001"]["review_required"]

        self.assertEqual(len(again()), 1)
        self.assertEqual((assess.differs(fw["checks"]["OBS_DS_002"], 1300, 1296), assess.differs(fw["checks"]["OBS_REV_004"], 4, -2)),
                         (False, True))  # a figure made more precise differs in nothing, unless it crosses the threshold of a test
        self.assertFalse(assess.differs(fw["checks"]["OBS_ACTIVITY_001"], ["none", "farm_produce"], ["farm_produce", "none"]))  # nor
        # the same options in another order
        memory["recorded_information"]["F-005"]["answers"] = [{"check": "OBS_REV_001", "value": False}]  # had they answered a check differently,
        self.assertIn("F-005 from S-001 was contradicted by F-008 from S-002. Read again what else rests on S-001: F-007", again())
        memory["recorded_information"]["F-007"]["rev"] = 9  # a review is required until its entry from the teaser is sent again
        self.assertEqual(again(), [])
        wanted = {(call["check"], call["wanted"]) for call in assess.called_for(rows, memory, fw)}
        self.assertEqual(wanted, {("OBS_INPUT_001", "a relationship of type supplies_to"), ("OBS_DEBT_001", "a relationship of type lends_to")})
        memory["entities"].update({"G-001": {"kind": "group", "name": "Cedar group"}, "P-009": {"kind": "party", "name": "A bank"}})
        memory["relationships"]["R-900"] = {"from": "P-001", "type": "member_of", "to": "G-001", "state": "confirmed"}
        owes = [{"check": "OBS_DEBT_001", "for": "G-001", "state": "answered", "value": True}]  # the group owes money: a lender is called for
        self.assertEqual(len(assess.called_for(owes, memory, fw)), 1)
        memory["relationships"]["R-901"] = {"from": "P-009", "type": "lends_to", "to": "P-001", "state": "confirmed"}  # linked to the company that
        self.assertEqual(assess.called_for(owes, memory, fw), [])  # owes the debt, a member of the group: that is the group's lender
        memory["relationships"]["R-900"]["state"] = "ended"  # once the company has left the group, its lender is no longer the group's
        self.assertEqual(len(assess.called_for(owes, memory, fw)), 1)
        memory["relationships"]["R-900"]["state"] = "confirmed"
        same = pages.topic_lines([currency, dict(currency, **{"for": "P-003"})], memory, fw)  # two parties with the same signal: one line
        self.assertIn("- **Risk signal:** Currency risk (Cedar Foods Ltd; Bluegate Supermarkets). The answer goes against", same[0])
        memory["entities"]["J-001"]["kind"] = "asset"  # without a project, the spending plan calls for one
        self.assertIn(("OBS_CAPEX_PLAN_001", "a project"), {(c["check"], c["wanted"]) for c in assess.called_for(rows, memory, fw)})

    def test_the_case_by_the_parts_of_a_memo(self):
        said = run("show", self.deal, "memo")[1]
        self.assertIn("## 3. Financials\n\nThree years and the latest period side by side", said)  # each part says what it holds
        self.assertIn("- **Profitability (Cedar Foods Ltd)**, resilience assumption: adverse finding, assumption contradicted, with 1 of its 3 tests answered.\n  - Against: The party's margin has held over "
                      "the last two years [OBS_COST_004, F-012].\n  - Still to test: OBS_COST_007, OBS_COST_008.", said)
        self.assertIn("  - Risk signal: No more than a small part of the party's debt is owed in a currency other than that of the cash "
                      "flow that services it [OBS_FX_008, F-007].\n  - Mitigation checks not known: OBS_FX_PASSTHROUGH_001,", said)
        self.assertIn("  - Decision D-002: Cedar is to propose how it will cover the euro loan", said)
        self.assertIn("  - Still to test: OBS_FX_009, OBS_FX_CAPEX_001; 2 more await an earlier answer or a name.", said)
        self.assertIn("- **Key customer (Cedar Foods Ltd sells_to Bluegate Supermarkets)**, resilience assumption: supporting evidence needed, with 1 of its 5 tests answered.", said)
        self.assertIn("  - In favour: The customer pays on time [OBS_OFFTAKER_004, F-014] (client statement only).", said)  # with what it rests on
        self.assertIn("  - Measured: What is the total debt outstanding, including leases and shareholder loans? 1300 KES m [OBS_DEBT_002, F-011].", said)
        self.assertIn("- Not yet tested: for the opportunity: Impact and additionality, Development outcomes reached.", said)
        self.assertIn("## 10. Values by date", said)  # last, what the record holds under a label: the material of the tables
        self.assertIn("- **Cedar Foods Ltd**\n  - Legal name: Cedar Foods Ltd at 2026-10-20 [F-001]\n", said)
        self.assertIn("  - Revenue: 4060 KES m at 2025-12-31 [F-008]\n", said)
        self.assertIn("## 8. Risks and mitigation measures", said)  # what the decision turns on, drawn together
        self.assertIn("- Profitability (Cedar Foods Ltd): adverse finding, assumption contradicted, in part 3.\n- Currency risk (Cedar Foods Ltd): under a risk signal, in part 3.", said)
        self.assertIn("- Agreed action: D-002: Cedar is to propose", said.split("## 9. Decision")[1])
        one = run("show", self.deal, "memo", "impact")[1]  # one part alone
        self.assertTrue(one.startswith("## 7. Impact and additionality") and one.count("\n## ") == 0)
        self.assertIn("show memo takes no part, or one of: transaction, business,", run("show", self.deal, "memo", "nothing")[1])
        deal = self.copy()  # an institution gives the parts of its own memo. A topic it leaves out stays visible
        path = os.path.join(deal, files.INSTITUTION)
        layer = dict(files.read_json(deal, files.INSTITUTION), memo={"parts": [
            {"id": "risks", "title": "Risks first", "draws": "risks"}, {"id": "credit", "title": "Credit", "assessment_topic_ids": ["CAS_FX_001"]},
            {"id": "impact", "title": "Impact", "assessment_topic_ids": ["CAS_ENERGY_RESOURCE_001"]}, {"id": "ask", "title": "The ask", "draws": "decision"}]})
        with open(path, "w", encoding="utf-8") as f:
            json.dump(layer, f)
        own = run("show", deal, "memo")[1]
        self.assertIn("## 2. Credit\n\n- **Currency risk (Cedar Foods Ltd)**", own)
        self.assertIn("## 3. Impact\n\n- No assessment topic of this part is asked of this deal.", own)  # a topic that does not apply here
        self.assertIn("- **Profitability (Cedar Foods Ltd)**", own.split("## 5. In no part of the memo")[1])
        self.assertIn("## 1. Risks first\n\n- Currency risk (Cedar Foods Ltd): under a risk signal, in part 2.\n"  # the risks come first here,
                      "- Profitability (Cedar Foods Ltd): adverse finding, assumption contradicted, in part 5.", own)  # and hold what a later part and no part found
        memory, fw = files.read_json(deal, files.MEMORY), framework.effective(deal)  # two that stand the same share one entry
        rows, out = assess.assess(memory, fw), io.StringIO()
        with contextlib.redirect_stdout(out):
            show_memo(memory, fw, rows + [dict(row, **{"for": "P-003"}) for row in rows if row["assessment_topic_id"] == "CAS_FX_001"], ["credit"])
        self.assertIn("- **Currency risk (Cedar Foods Ltd; Bluegate Supermarkets)**, resilience assumption: not yet tested, with 0 of its 5 tests answered.", out.getvalue())
        run("adjust", deal, self.handed([{"do": "change", "target": "CAS_FX_001", "set": {"statement_type": "necessary_condition", "basis": "observed"}, "reason": "A test."},
                                         {"do": "change", "target": "part:credit", "set": {"title": "Credit risk"}, "reason": "Its name here."}]))
        run("add", deal, self.handed({"recorded_information": [{"id": "F-007", "answers": [{"check": "OBS_FX_009", "value": False}]}]}))
        own = run("show", deal, "memo")[1]  # a part can be changed like a stage, and a necessary condition that fails is said first
        self.assertIn("## 2. Credit risk", own)
        self.assertIn("- A necessary condition is not met: Currency risk (Cedar Foods Ltd). The deal cannot go ahead as specified", own)
        fw = framework.effective(self.deal)
        fw["memo"]["parts"][0]["assessment_topic_ids"] += ["CAS_FX_001", "CAS_NOTHING_001"]
        self.assertEqual([line for line in framework.problems(fw) if "memo" in line], [
            "the memo names CAS_FX_001, which is named twice", "the memo names CAS_NOTHING_001, which is no assessment topic"])
        own = {"id": "DEAL_MILK_001", "title": "Milk price", "assessment_area": "business", "testable_statement": "The price of milk is capped.", "due_by": "diligence",
               "applies_to": ["borrower"], "checks": [{"id": "DEAL_MILK_002", "question": "Is the price capped?", "answer": "yes_no",
                                                       "assumption": "The price of milk is capped", "contradicted_by": "no"}]}
        run("adjust", deal, self.handed({"do": "add", "assessment_topic": own, "reason": "A topic of this deal alone."}))
        run("add", deal, self.handed({"recorded_information": [{"id": "F-012", "add": {"answers": [{"check": "DEAL_MILK_002", "value": False}]}}]}))
        own = run("show", deal, "memo")[1]  # a topic of the deal's own has no type and no part: it shows, also among the risks
        self.assertIn("- **Milk price (Cedar Foods Ltd)**: adverse finding, with 1 of its 1 tests answered.", own.split("In no part of the memo")[1])
        self.assertIn("- Milk price (Cedar Foods Ltd): adverse finding, in part 5.", own.split("## 2.")[0])
        base = files.read_json(deal, files.BASE)  # a folder whose framework came before the index says how to get it
        del base["memo"]
        with open(os.path.join(deal, files.BASE), "w", encoding="utf-8") as f:
            json.dump(base, f)
        with open(path, "w", encoding="utf-8") as f:
            json.dump({key: value for key, value in layer.items() if key != "memo"}, f)
        self.assertIn("holds no index of a memo. Bring it in with: upgrade <folder>", run("show", deal, "memo")[1])

    def test_a_favourable_answer_is_held_against_the_note_of_its_check(self):
        deal = self.copy()
        said = run("add", deal, self.handed({"recorded_information": [{"about": "P-001", "statement": "The three largest customers bring in 45% of revenue.",
                                                        "source": "S-002", "answers": [{"check": "OBS_REV_003", "value": False},
                                                                                       {"check": "OBS_COST_007", "value": False}]}]}))[1]
        self.assertIn("Note: OBS_REV_003 is answered in favour. Hold the answer against what its note asks: Half is a guide.", said)
        self.assertNotIn("Note: OBS_COST_007", said)  # an adverse answer is believed whatever it rests on
        again = run("add", deal, self.handed({"recorded_information": [{"id": "F-020", "place": "note 5"}]}))[1]  # the same answer, said once
        self.assertNotIn("is answered in favour", again)

    def test_a_mark_that_names_a_replaced_fact_is_reported(self):
        deal = self.copy()
        run("adjust", deal, self.handed({"do": "change", "target": "OBS_REV_001", "by": "assistant", "reason": "Marked as material.",
                                         "set": {"matters": "Revenue is the base of the case (F-005)."}}))
        self.assertIn("- OBS_REV_001: names F-005, which is outdated (replaced by F-008)", run("check", deal)[1])

    def test_not_now_lasts_until_the_stage_changes(self):
        memory = self.memory()
        self.assertEqual(self.rows(memory)["OBS_INS_001", "P-001"]["state"], "deferred")
        memory["deal"]["stage"] = "diligence"
        self.assertEqual(self.rows(memory)["OBS_INS_001", "P-001"]["state"], "open")
        deal = self.copy()  # "not for this deal" lasts: the check is excluded
        run("adjust", deal, self.handed({"do": "switch_off", "target": "OBS_INS_001", "strength": "not_for_this_deal", "reason": "Insured by the group."}))
        rows = {(row["check"], row["for"]): row for row in assess.assess(memory, framework.effective(deal))}
        self.assertEqual((rows["OBS_INS_001", "P-001"]["state"], rows["OBS_INS_001", "P-001"]["reason"]), ("excluded", "Insured by the group."))

    def test_a_locked_check_cannot_be_switched_off(self):
        code, said = run("adjust", self.deal, self.handed(
            {"do": "switch_off", "target": "OBS_SANC_001", "strength": "not_for_this_deal", "reason": "Not needed."}))
        self.assertEqual(code, 1)
        self.assertIn("locked by the institution", said)
        code, said = run("adjust", self.deal, self.handed(  # nor through its indicator
            {"do": "switch_off", "target": "CAS_SANCTIONS_001", "strength": "not_now", "reason": "Not needed."}))
        self.assertIn("locked by the institution", said)

    def test_a_malformed_change_is_refused_whole(self):
        before = store.revision(self.memory())
        code, said = run("add", self.deal, self.handed({
            "sources": [{"title": "A good source", "kind": "call"}],
            "recorded_information": [{"about": "P-001", "statement": "A fact without a real source.", "source": "S-999"}]}))
        self.assertEqual(code, 1)
        self.assertIn("Nothing was recorded", said)
        self.assertEqual(store.revision(self.memory()), before)

    def test_the_same_change_is_not_applied_twice(self):
        before = store.revision(self.memory())
        _, said = run("add", self.deal, os.path.join(EXAMPLE, "changes", "1-teaser.json"))
        self.assertIn("Already recorded", said)
        _, said = run("add", self.deal, self.handed({"entities": [{"kind": "party", "name": "A trial"}]}), "--try")
        self.assertIn("A trial run: nothing was written. It would be recorded as revision", said)
        self.assertEqual(store.revision(self.memory()), before)

    def test_the_log_shows_a_change_made_outside_the_tool(self):
        memory = self.memory()
        self.assertEqual(store.verify(memory), [])
        memory["recorded_information"]["F-008"]["value"] = 9999
        self.assertEqual(len(store.verify(memory)), 1)

    def test_the_tool_does_not_write_outside_the_deal_folder(self):
        with self.assertRaises(files.Refused):
            files.write(self.deal, "../outside.txt", "no")

    def test_the_page_is_filled_in_and_checked(self):
        with open(self.page, encoding="utf-8") as f:
            text = f.read()
        self.assertIn("| Revenue | 4060 KES m | 2025-12-31 | F-008 |", text)
        self.assertIn("- S-002 Annual report 2025", text)
        damaged = text.replace("<!-- tool:end -->", "", 1)  # a page that lost the end marker of its first part
        self.assertIn("**Debt.** Borrowings were KES 1,300m", pages.fill(damaged, "glance", ["new"]))
        self.assertEqual(run("check", self.deal)[1].strip(), "No problems found.")

    def test_check_reads_paragraph_by_paragraph(self):
        deal = self.copy()

        def found(text, path="Wiki/revenue.md"):
            os.makedirs(os.path.dirname(os.path.join(deal, path)), exist_ok=True)
            with open(os.path.join(deal, path), "w", encoding="utf-8") as f:
                f.write("---\ntitle: Revenue\nabout: CAS_REVENUE_001\n---\n\n## What we know\n\n" + text)
            lone = "Wiki/revenue.md: no other page links to it"  # true of this page in every case below
            said = pages.problems(deal, files.read_json(deal, files.MEMORY), framework.effective(deal)["checks"])
            self.assertIn(lone, said)
            return [line for line in said if line != lone]

        # A number must be in a record cited in its own paragraph: here the second one cites the fact on borrowings.
        self.assertEqual(found("Revenue was KES 4,060m in 2025 [F-008].\n\n- Borrowings were KES 4,060m [F-011].\n"), [
            'Wiki/revenue.md: "Borrowings were KES 4,060m [F-011]. ..." has 4060, '
            'which no record cited in that paragraph holds. It is in F-008'])  # and the fact that holds it is named
        # A fact that was replaced may be cited after the word that marks it. Without the word it is reported.
        self.assertEqual(found("Revenue was KES 4,060m in 2025 [F-008]. Outdated: the teaser gave about KES 4.1bn [F-005].\n"), [])
        self.assertIn("cites F-005, which is outdated (replaced by F-008)", found("Revenue was about KES 4.1bn in 2025 [F-005].\n")[0])
        self.assertEqual(len(found("Revenue was KES 4,060m in 2025 [F-008]. Disputed: the teaser gave KES 4.1bn [F-005].\n")), 1)  # the wrong word
        self.assertEqual(found("Revenue was KES 4,060m [F-008]. Disputed: another figure. Outdated: the teaser gave KES 4.1bn [F-005].\n"), [])
        self.assertEqual(found("**Earlier.** Outdated: the teaser gave about KES 4.1bn [F-005].\n"), [])  # after a lead-in in bold
        # The head row of a table names the columns and is not read. A figure cites in its own row.
        self.assertEqual(found("| | 2025 |\n|---|---|\n| Revenue | KES 4,060m [F-008] |\n"), [])
        # A link to a page that is not there is reported. Working notes say how to work, and need not cite.
        self.assertIn("links to plant.md, which is not there", found("See [the plant](plant.md) [F-008].\n")[0])
        self.assertEqual(found("Revenue was KES 4,060m in 2025 [F-008].\n"), [])
        self.assertEqual(found("The analyst asked on 12/11/2026 for 150 words on the plant.\n", "Wiki/working-notes.md"), [])
        run("add", deal, self.handed({"deal": {"avoid": ["cheap loan"]}}))  # a wording the analyst asked to keep out
        self.assertIn("holds a wording to avoid: cheap loan", found("The loan is cheap for a company with revenue of KES 4,060m [F-008].\n")[0])
        self.assertEqual(found("The loan is in euros [F-008]. Milk is cheap.\n"), [])  # the words are not in one sentence
        run("add", deal, self.handed({"recorded_information": [{"about": "P-001", "statement": "Cash was KES 16,415.23m.", "source": "S-002"}]}))
        self.assertTrue(found("Cash was KES 16,415m [F-008].\n")[0].endswith("holds. F-020 holds 16,415.23"))  # a figure cut short
        # A figure passes rounded at the precision the page writes, with a scale word on either side. Cut short, it does not.
        self.assertEqual(found("Revenue was about KES 4.1 billion [F-008]. Cash was KES 16.42bn [F-020].\n"), [])
        self.assertIn("has 4.2, 16.41, which no record", found("Revenue was KES 4.2bn [F-008]. Cash was KES 16.41bn [F-020].\n")[0])
        self.assertIn("has 4060 with another scale word, which", found("Revenue was KES 4,060bn [F-008].\n")[0])  # the scale word does not match
        said = run("check", deal, "revenue.md")[1]  # the problems of that page alone
        self.assertEqual((len(said.splitlines()), said.splitlines()[-1]), (2, "- Wiki/revenue.md: no other page links to it"))
        for other in ("./revenue.md", os.path.join(deal, "Wiki", "revenue.md")):  # the same page
            self.assertEqual(run("check", deal, other)[1], said)
        self.assertIn("is no page of the wiki and no draft", run("check", deal, "wiki.html")[1])
        self.assertTrue(found("The fleet counts 13 trucks [F-019].\n")[0].endswith("paragraph holds"))  # 13 only in an ID it cites
        # A page that a text refers to is no figure, and a fact's page backs none.
        run("add", deal, self.handed({"recorded_information": [{"about": "P-001", "statement": "Cedar owns its trucks.", "source": "S-002", "place": "page 47"}]}))
        self.assertEqual(found("Revenue was KES 4,060m (p. 22), and the debt is on pages 31 to 33 [F-008].\n"), [])
        self.assertTrue(found("Cedar has 47 trucks [F-021].\n")[0].endswith("paragraph holds"))
        # The framework's own figure, such as a threshold, passes beside the check it belongs to.
        self.assertEqual(found("Revenue was KES 4,060m [F-008]. The cover is to be at least 1.2 times: see OBS_DS_003.\n"), [])
        self.assertIn("has 1.2, which no record", found("Revenue was KES 4,060m [F-008]. The cover is to be at least 1.2 times.\n")[0])
        run("add", deal, self.handed({"recorded_information": [{"about": "P-001", "statement": "Cash flow covered debt service 0.9 times in 2025.", "source": "S-002",
                                                 "information_origin": "inference", "answers": [{"check": "OBS_DS_003", "value": 0.9}]}]}))
        self.assertIn("has 1.2, which no record", found("The cover was 1.2 times [F-022].\n")[0])  # not beside a fact that answers it:
        self.assertEqual(found("The cover was 0.9 times, against the 1.2 of OBS_DS_003 [F-022].\n"), [])  # a wrong figure could hide there
        self.assertEqual(found("The table is on page 1,204, and the plan is for pages 3 to 5 [F-008].\n"), [])  # a page with a separator
        self.assertEqual([{n for n, _, _ in pages.numbers(text)} for text in ("page 1,204", "pages 3 to 5 million", "p. 22 and 4,060")],
                         [set(), {5.0}, {4060.0}])  # a figure after a page is still read
        self.assertEqual(found("The cover was 0.9 times, against 1.2 (OBS_DS_003, CAS_COST_001) [F-022].\n", "Output/cip.md"), [
            "Output/cip.md: names CAS_COST_001, OBS_DS_003. Whoever reads a draft does not know a check or an assessment topic by its ID: say what it asks"])
        # In a draft a check is named only as a citation, in square brackets: its threshold then passes while its test is open.
        self.assertEqual(found("Revenue was KES 4,060m [F-008]. The cover is still to work out, against 1.2 times [OBS_DS_003].\n", "Output/cip.md"), [])
        os.remove(os.path.join(deal, "Output", "cip.md"))
        # The drafts are read the same way.
        self.assertIn("Output/fp.md", found("Revenue was KES 5,555m [F-008].\n", "Output/fp.md")[0])
        self.assertEqual(found("Revenue was KES 5,555m [F-008].\n", "Output/fp.md"),  # a draft that went out is left alone
                         found("Revenue was KES 6,666m [F-008].\n", "Output/sent/fp-v1.md"))

    def test_few_pages_and_a_view_for_a_browser(self):
        self.assertEqual(sorted(pages.all_pages(self.deal)),  # a page for the deal, the borrower and the project only
                         ["Wiki/cedar-foods-ltd.md", "Wiki/overview.md", "Wiki/second-uht-line.md"])
        contents = files.read(self.deal, "Wiki/index.md")
        self.assertIn("- [Cedar Foods Ltd](cedar-foods-ltd.md): Cedar Foods Ltd is a dairy processor in Nakuru, Kenya, "
                      "and the borrower of the proposed EUR 12m loan.\n", contents)
        self.assertIn("- P-003 Bluegate Supermarkets: party, customer", contents)
        self.assertEqual(pages.lead("# Blue\n\nBlue Co. Ltd sells milk under Decree No. 12 in Thika Town [F-001]. It is small.\n"),
                         "Blue Co. Ltd sells milk under Decree No. 12 in Thika Town.")  # cut at the sentence, not at an abbreviation
        glance = files.read(self.deal, "Wiki/overview.md")
        self.assertIn("- P-001 [Cedar Foods Ltd](cedar-foods-ltd.md): party, borrower. Borrows EUR 12m senior loan "
                      "(R-001); sells to Bluegate Supermarkets (R-003).", glance)
        self.assertIn("**Risk signal:** Currency risk ([Cedar Foods Ltd](cedar-foods-ltd.md)). The answer goes against: "
                      "No more than a small part", glance)
        self.assertIn("(OBS_FX_008). That shows an exposure, not that the assumption fails. To test: The party can service its debt after "
                      "a fall of its earning currency as deep as the worst of the last ten years (OBS_FX_009). Decision: D-002.", glance)
        self.assertIn("**Adverse finding, assumption contradicted:** Profitability (", glance)  # the CFO said the margin fell
        self.assertTrue(contents.rstrip().endswith("what is answered, what is open and what it awaits."))  # the checks come last
        checks = files.read(self.deal, "Wiki/checks.md")
        self.assertIn("| answered | Does the party earn any of its revenue in a foreign currency, or at prices that are set in one? "
                      "`OBS_FX_001` | [Cedar Foods Ltd](cedar-foods-ltd.md) | no [F-010] | Screening |", checks)
        self.assertIn("until `OBS_FX_007` is answered: Does the party pay any of its costs in a foreign currency", checks)
        self.assertIn("| answered, limited evidence, client statement only | Over the last twelve months, has the customer paid", checks)  # the CFO's word
        self.assertIn("Open, by the stage each is ideally answered by: Screening ", checks)
        self.assertIn("| yes (**a risk signal**) [F-007] |", checks)
        self.assertIn("Adverse findings: 1. Risk signals, which show an exposure and call for a test: 1.", checks)
        self.assertIn("| awaiting a named entity |", checks)  # the guarantor is not named yet
        self.assertIn("*The party earns its margin from its ordinary business, and that margin has held through good years and bad.* "
                      "Assessment status: adverse finding, assumption contradicted for [Cedar Foods Ltd](cedar-foods-ltd.md).", checks)
        self.assertIn("| Mitigation check: Is everything that is paid out owed to a lender", checks)  # a mitigation check says what it is
        self.assertIn("`OBS_ENV_002` | [Cedar Foods Ltd](cedar-foods-ltd.md); [Second UHT line](second-uht-line.md) |",
                      checks)  # one row for a check that stands the same for two entities
        template, view = files.packaged("wiki.html"), files.read(self.deal, "Wiki/wiki.html")
        loads = [mark for mark in ("://", "<link", " src=", "@import", "url(") if mark in template]
        self.assertEqual(loads, [])  # it loads nothing: no script, style, font or picture from elsewhere
        with open(os.path.join(ROOT, "pyproject.toml"), encoding="utf-8") as f:
            self.assertIn('"wiki.html"', f.read())  # an installed copy of the tool needs the template too
        data = json.loads(view.split('<script id="data" type="application/json">')[1].split("</script>")[0])
        self.assertEqual(sorted(data["pages"]),  # every page, and those the tool writes
                         ["cedar-foods-ltd.md", "checks.md", "index.md", "overview.md", "second-uht-line.md", "sources.md", "timeline.md"])
        self.assertIn("- S-002 Annual report 2025: audited_annual_report, 2026-03-28, read: part, entries: 4. [Original](",
                      data["pages"]["sources.md"])
        self.assertEqual((data["recorded_information"]["F-008"]["value"], data["sources"]["S-002"]["where"]),
                         (4060, "Sources/Cedar Foods annual report 2025 extract.md"))
        self.assertNotIn("F-005", data["recorded_information"])  # an entry that was replaced is in the view only where a page cites it

    def test_the_timeline_lists_the_log_newest_first(self):
        timeline = files.read(self.deal, "Wiki/timeline.md")
        self.assertLess(timeline.index("**Revision 5**"), timeline.index("**Revision 4**, "))
        self.assertIn("Notes of the call with the CFO on 12 November (1 source, 8 entries", timeline)
        deal = self.copy()
        with open(os.path.join(deal, "Wiki", "timeline.md"), "a", encoding="utf-8") as f:
            f.write("\nRevenue was KES 9,999m in 2025.\n")  # the tool's page: not read by check, nor counted as written
        self.assertEqual(run("check", deal)[1], "No problems found.\n")
        self.assertNotIn("timeline.md", next(line for line in run("pages", deal)[1].splitlines() if line.startswith("Words you wrote")))
        files.write(deal, "Wiki/timeline.md", "# Our timeline\n")  # a page of the analyst's, from before 0.9.0
        self.assertEqual(("Wrote no timeline" in run("pages", deal)[1], files.read(deal, "Wiki/timeline.md")), (True, "# Our timeline\n"))

    def test_a_page_can_describe_several_subjects(self):
        deal = self.copy()
        with open(os.path.join(deal, "Wiki", "customers.md"), "w", encoding="utf-8") as f:
            f.write("---\ntitle: Customers\nabout: CAS_REVENUE_001, P-003\n---\n\nBluegate buys 31% of revenue [F-009].\n")
        run("pages", deal)
        self.assertNotIn("- P-003 Bluegate", files.read(deal, "Wiki/index.md"))  # no longer without a page
        self.assertIn("sells to [Bluegate Supermarkets](customers.md)",
                      files.read(deal, "Wiki/cedar-foods-ltd.md"))
        os.remove(os.path.join(deal, "Wiki", "cedar-foods-ltd.md"))
        with open(os.path.join(deal, "Wiki", "history.md"), "w", encoding="utf-8") as f:
            f.write("---\ntitle: History\nabout:\n---\n\nCedar Foods was founded in Nakuru [F-001].\n")
        self.assertIn("Created 1 page for you to write: Wiki/cedar-foods-ltd.md", run("pages", deal)[1])  # the history is nobody's own page:
        self.assertIn("[Cedar Foods Ltd](cedar-foods-ltd.md)", files.read(deal, "Wiki/overview.md"))  # made again
        os.remove(os.path.join(deal, "Wiki", "cedar-foods-ltd.md"))
        line = files.read(deal, "Wiki/second-uht-line.md").replace("about: J-001", "about: J-001, P-001")
        files.write(deal, "Wiki/second-uht-line.md", line)
        self.assertNotIn("Created", run("pages", deal)[1])  # a page about subjects that names it second is its page
        files.write(deal, "Output/FP v1.md", "# FP\n\nSee [the line](../Wiki/second-uht-line.md) [F-005].\n")
        files.write(deal, "Wiki/fp.md", "---\ntitle: FP\nabout:\n---\n\n[The FP](../Output/FP%20v1.md).\n")
        run("pages", deal)  # a draft is not in the view, and a link to it from a page is a link to the file
        self.assertEqual(("FP v1.md" in files.read(deal, "Wiki/wiki.html"), "Wiki/fp.md: links" in run("check", deal)[1]), (False, False))

    def test_the_entry_sheet_shows_values_and_gaps(self):
        sheet = "\n".join(assess.sheet(self.memory(), framework.effective(self.deal)))
        self.assertIn("| Revenue, last financial year | CIP | 4060 KES m | 2025-12-31 | F-008 | S-002 |", sheet)
        self.assertIn("| Sector code | CIP | **missing** |", sheet)


def old_names(item, where="framework"):
    """A framework under the names of an earlier version: the inverse of framework.renamed."""
    if isinstance(item, list):
        return [old_names(one, where) for one in item]
    if not isinstance(item, dict):
        return item
    names = {now: was for was, now in framework.RENAMED.get(where, {}).items()}
    values = {now: was for was, now in framework.RENAMED["values"].items()}
    found = {}
    for key, value in item.items():
        inside = framework.INSIDE.get(key)
        value = values.get(value, value) if key in framework.VALUED else value
        found[names.get(key, key)] = old_names(value, inside) if inside and where not in ("leads_to", "calls_for") else value
    if where == "area" and found["id"] == "relationships":
        found.update(id="links", title="Links")
    return found


class Format1(unittest.TestCase):
    """A deal folder made by version 0.13 of the tool, with the record in format 1 and the framework under its old names."""
    FIXTURE = os.path.join(ROOT, "tests", "fixtures", "format-1")

    def setUp(self):
        self.deal = os.path.join(tempfile.mkdtemp(), "deal")
        self.addCleanup(shutil.rmtree, os.path.dirname(self.deal))
        os.makedirs(os.path.join(self.deal, "Internal", "record"))
        for name in ("record.json", "deal.json", "institution.json"):
            shutil.copy(os.path.join(self.FIXTURE, name), os.path.join(self.deal, "Internal", "record", name))
        files.write_json(self.deal, "Internal/record/base.json", dict(old_names(files.packaged_framework()), version="5.1.0"))
        files.WRITTEN.clear()

    def text(self):
        return files.read(self.deal, files.MEMORY) or files.read(self.deal, "Internal/record/record.json")

    def test_the_mapping_goes_both_ways(self):
        fw = files.packaged_framework()
        self.assertEqual(framework.renamed(dict(old_names(fw), version=fw["version"])), fw)
        self.assertEqual(framework.renamed(fw), fw)  # what has the new names already comes back the same

    def test_a_folder_of_format_1_is_refused_until_upgrade(self):
        for command in (("status",), ("show", "log"), ("check",), ("pages",)):
            self.assertEqual(run(command[0], self.deal, *command[1:])[1], "Refused: This folder was made by an earlier version "
                             "of the tool. Run: upgrade <folder>\n")
        self.assertIn("Run: upgrade <folder>", run("doctor", self.deal)[1])

    def test_upgrade_takes_the_record_to_format_2(self):
        before = json.loads(self.text())
        said = run("upgrade", self.deal)[1]
        self.assertIn("The record is now format 2. The record as it was is kept in Wiki/record/record.format-1.json.", said)
        memory = files.read_json(self.deal, files.MEMORY)
        self.assertEqual(list(memory), ["format", "deal", "sources", "recorded_information", "entities", "relationships",
                                        "decisions", "questions", "log"])
        for was, now in (("facts", "recorded_information"), ("subjects", "entities"), ("links", "relationships"),
                         ("sources", "sources"), ("decisions", "decisions"), ("questions", "questions")):
            self.assertEqual(list(memory[now]), list(before[was]))  # every ID kept
        self.assertEqual([fact.get("information_origin") for fact in memory["recorded_information"].values()],
                         [fact.get("said_by") for fact in before["facts"].values()])
        self.assertFalse(any("said_by" in fact for fact in memory["recorded_information"].values()))
        self.assertEqual((memory["format"], memory["deal"]["framework"]), (2, files.packaged_framework()["version"]))
        self.assertEqual(memory["log"][:len(before["log"])], before["log"])  # the history is kept as it was
        self.assertEqual(store.verify(memory), [])
        entry = memory["log"][len(before["log"])]
        self.assertEqual(entry["by"], "tool")
        self.assertTrue(entry["note"].startswith("Record migrated from format 1 to format 2: facts to recorded_information"))
        self.assertTrue(entry["note"].endswith(f"Fingerprint of the format 1 record: {before['log'][-1]['state']}."))
        with open(os.path.join(self.FIXTURE, "record.json"), encoding="utf-8") as f:
            self.assertEqual(files.read(self.deal, files.OLD_FORMAT), f.read())  # the record as it was, beside the new one
        self.assertEqual(memory["sources"]["S-001"]["where"], "Sources/Cedar Foods teaser.md")
        institution = files.read_json(self.deal, files.INSTITUTION)
        self.assertEqual((institution["scope"], institution["adjustments"][-1]["target"], institution["memo"]["parts"][0]["assessment_topic_ids"]),
                         ("institution", "relationship:guarantees", ["CAS_FX_001", "CAS_COST_001"]))
        added = files.read_json(self.deal, files.DEAL_ADJUSTMENTS)["adjustments"][-1]["check"]
        self.assertEqual(added["contradicted_by"], "no")
        self.assertIn(STATUS_AFTER_ADJUST, run("status", self.deal)[1])  # the counts of the folder before the change
        self.assertIn(f"framework {files.packaged_framework()['version']}.", run("doctor", self.deal)[1])  # and doctor reads it
        run("pages", self.deal)  # the fixture holds no documents: check finds nothing else
        self.assertEqual(run("check", self.deal)[1], "- Not in this copy of the folder, so not checked, and a quotation only where "
                                                     "its text is here: S-001, S-002, S-003\n")

    def test_upgrade_twice_changes_nothing_the_second_time(self):
        run("upgrade", self.deal)
        record, institution = self.text(), files.read(self.deal, files.INSTITUTION)
        said = run("upgrade", self.deal)[1]
        self.assertNotIn("format 2", said)
        self.assertEqual((self.text(), files.read(self.deal, files.INSTITUTION)), (record, institution))

    def test_a_record_that_cannot_be_mapped_is_refused_and_left_as_it_was(self):
        memory = json.loads(self.text())
        memory["facts"]["F-001"]["spoken_by"] = "client"  # a field that neither format knows
        files.write_json(self.deal, "Internal/record/record.json", memory)
        before = self.text()
        said = run("upgrade", self.deal)[1]
        self.assertIn("facts F-001: a field that no format knows: 'spoken_by'", said)
        self.assertEqual(self.text(), before)
        self.assertIsNone(files.read(self.deal, files.OLD_FORMAT))
        memory["facts"]["F-001"]["information_origin"] = memory["facts"]["F-001"].pop("spoken_by")  # and one with both names
        files.write_json(self.deal, files.MEMORY, memory)
        self.assertIn("facts F-001: has both said_by and information_origin", run("upgrade", self.deal)[1])

    def test_a_set_of_changes_with_the_old_names_is_refused(self):
        run("upgrade", self.deal)
        change = os.path.join(self.deal, "handed.json")
        with open(change, "w", encoding="utf-8") as f:
            json.dump({"facts": [{"about": "P-001", "statement": "A.", "source": "S-001", "said_by": "client"}],
                       "defaults": {"subjects": {}}}, f)
        code, said = run("add", self.deal, change)
        self.assertEqual((code, said), (1, "Refused: Nothing was recorded.\nfacts is now recorded_information\n"
                                           "said_by is now information_origin\nsubjects is now entities\n"))

    def test_an_institution_file_with_the_old_names_is_converted_on_the_way_in(self):
        deal = os.path.join(os.path.dirname(self.deal), "new")
        said = run("start", deal, "--name", "New", "--institution", os.path.join(self.FIXTURE, "institution.json"))[1]
        self.assertIn("The institution's adjustments used the names of an earlier version, and were taken to the names this version uses.", said)
        self.assertEqual(files.read_json(deal, files.INSTITUTION)["scope"], "institution")


if __name__ == "__main__":
    unittest.main()
