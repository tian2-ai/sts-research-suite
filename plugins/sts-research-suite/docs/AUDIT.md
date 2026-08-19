# Publication audit

Suite: Regeneron STS Research Suite  
Audit date: 2026-08-19  
Release: 0.1.0

## Findings and release-copy changes

- Canonical source: `~/ai-config/skills/mine`; the installed `.agents`/Claude entries resolve to that maintained source.
- Public copies strip unsupported `argument-hint`, `rubric_version`, and `skill_version` frontmatter keys so current Codex validation accepts them.
- Machine-specific absolute paths, AppleDouble files, bytecode, and caches are excluded.
- Secret-pattern scan found no API keys, passwords, private keys, or credentials in the published copy.
- The canonical source directories were not edited; all audit fixes are release-copy changes.
- The old 2026 ten-task map, four-essay model and Q15/Q17/Q20 disclosure references were replaced with the 2027 twelve-task map.
- High-risk fields now point to Task 5 disclosures, Task 6 Q9–15, Task 7 Rules Wizard, Task 8 report and two Task 10 essays.
- Official 2027 application, rules, report and AI URLs are embedded at the decision points.

## Remaining limits

- Content was migrated to the STS 2027 twelve-task application and the November 5, 2026 deadline.
- Official task numbers, AI guidance and report rules can change; live Society for Science sources override the bundle.
- The scoring/OTT references are historical analytical aids, not promises of selection or official scores.
