# Bankability editorial and conceptual design kit

Version 0.6 · 9 December 2026 · companion to the visual design kit

This is primarily an editorial kit for Bankability: how to explain the problem, write naturally, use a consistent vocabulary and communicate a structured, curious approach to due diligence. Banks remain the main audience. The existing schema migration and wiki architecture briefs are retained under `implementation/` for the previously agreed pilot rebuild, but are not part of routine editorial work. The proposed vocabulary is authoritative for that rebuild, not a description of current code. This version shortens the active instructions and review, strengthens the executive example and adds examples from the earlier repository review.

## Start here

1. Start with [the short brief](START-HERE.md).
2. Use [canonical vocabulary](guidance/TERMINOLOGY.md) as the naming contract, and [agent instructions](CLAUDE.md) for standing guidance. The [editorial charter](EDITORIAL.md) explains the rationale.
3. Only for an explicitly commissioned AIssociate rebuild, start with [implementation handoff](implementation/HANDOFF.md), then the linked briefs.
4. Read the [executive and discovery benchmarks](guidance/EXECUTIVE-AND-DISCOVERY.md) for public introductions, product design and major changes. For ordinary writing, load only the relevant guidance and examples.

## Contents

| File | Purpose |
| --- | --- |
| [START-HERE.md](START-HERE.md) | Short orientation and priorities |
| [EDITORIAL.md](EDITORIAL.md) | Editorial identity and voice |
| [guidance/EXECUTIVE-AND-DISCOVERY.md](guidance/EXECUTIVE-AND-DISCOVERY.md) | Executive benchmark, exploration and user experience tests |
| [CLAUDE.md](CLAUDE.md) | Standing agent instructions |
| [guidance/TERMINOLOGY.md](guidance/TERMINOLOGY.md) | Canonical vocabulary and distinctions |
| [guidance/PROFESSIONAL-PERSPECTIVES.md](guidance/PROFESSIONAL-PERSPECTIVES.md) | Shared knowledge, specialist investigations and adjacent applications |
| [guidance/ARGUMENT.md](guidance/ARGUMENT.md) | Problem-first argument and executive communication |
| [guidance/MEDIA.md](guidance/MEDIA.md) | Medium-specific guidance |
| [guidance/CONTROLLED-ENGLISH.md](guidance/CONTROLLED-ENGLISH.md) | Selective ASD-STE100-inspired clarity, examples and guardrails |
| [guidance/OPEN-SOURCE.md](guidance/OPEN-SOURCE.md) | Genuine and restrained invitations to collaboration |
| [guidance/EXCLUSIONS.md](guidance/EXCLUSIONS.md) | Synthetic writing patterns to avoid |
| [implementation/HANDOFF.md](implementation/HANDOFF.md) | Rebuild instructions for Claude |
| [implementation/SCHEMA-MIGRATION.md](implementation/SCHEMA-MIGRATION.md) | Naming contract and safe breaking migration |
| [implementation/WIKI-ARCHITECTURE.md](implementation/WIKI-ARCHITECTURE.md) | Evolving transactions, investigations, evidence and navigation |
| [implementation/DEVELOPMENT-WIKI.md](implementation/DEVELOPMENT-WIKI.md) | Reader-facing methodology wiki and relationship between wikis |
| [references/REFERENCE-PASSAGES.md](references/REFERENCE-PASSAGES.md) | Voice specimens |
| [references/BEFORE-AFTER.md](references/BEFORE-AFTER.md) | Editorial rewrites |
| [references/REPOSITORY-EXAMPLES.md](references/REPOSITORY-EXAMPLES.md) | Actual repository wording and suggested rewrites |
| [review/QA-v06.md](review/QA-v06.md) | Editorial-first review and limitations |
| [review/EDITORIAL-REVIEW.md](review/EDITORIAL-REVIEW.md) | Review checklist |
| [review/QA-v02.md](review/QA-v02.md) | Historical v0.2 review and repository sources |
| [review/QA-v03.md](review/QA-v03.md) | Historical v0.3 findings and verification limits |
| [review/QA-v04.md](review/QA-v04.md) | Historical banking balance review |
| [review/QA-v05.md](review/QA-v05.md) | Adjacent-use review and verification limits |

## Integration

Extract this folder into a stable `editorial/` directory, replacing the older editorial kit, not the existing root CLAUDE.md or visual guidance. Add a reference to `editorial/CLAUDE.md` in root agent instructions. For editorial assignments, reference `editorial/CLAUDE.md` only, with the relevant guidance. Invoke `editorial/implementation/HANDOFF.md` separately when commissioning the agreed rebuild. The user has authorised a pilot schema change, not loss of evidence or an automatic merge to main. Historical documents and quotations retain their original terminology. The package does not contain executable migrations or implementation code.
