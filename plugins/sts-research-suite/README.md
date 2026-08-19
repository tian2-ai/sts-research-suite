# Regeneron STS Research Suite

This plugin packages 11 bilingual skills for the Regeneron Science Talent Search. It works as a
single installable plugin in Codex and Claude Code and is released under the MIT License.

## Install from GitHub

Codex:

```bash
codex plugin marketplace add tian2-ai/sts-research-suite
codex plugin add sts-research-suite@sts-research-suite
```

Start a **new Codex thread** after installation.

Claude Code:

```bash
claude plugin marketplace add tian2-ai/sts-research-suite --scope user
claude plugin install sts-research-suite@sts-research-suite --scope user
```

Restart Claude Code after installation. Interactive Claude commands use the same repository and
plugin name through `/plugin marketplace add` and `/plugin install`.

## Verify

```bash
cd plugins/sts-research-suite
python3 scripts/verify_package.py
```

See `docs/SKILL-INVENTORY.md`, `docs/AUDIT.md`, `docs/DEPENDENCIES.md`, and
`docs/VALIDATION.md` for provenance, audit changes, runtime limits and the release test plan.

## Important limits

- Content was migrated to the STS 2027 twelve-task application and the November 5, 2026 deadline.
- Official task numbers, AI guidance and report rules can change; live Society for Science sources override the bundle.
- The scoring/OTT references are historical analytical aids, not promises of selection or official scores.

## License

MIT. See `LICENSE`.
