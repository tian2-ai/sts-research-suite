# Regeneron STS Research Suite

Bilingual STS 2027 skills for applications, compliance, reports, evidence, evaluation, mentors, essays, and topic strategy.

This repository is a dual marketplace: the same public checkout installs in Codex and Claude Code.

## Install in Codex

```bash
codex plugin marketplace add tian2-ai/sts-research-suite
codex plugin add sts-research-suite@sts-research-suite
```

Start a **new Codex thread** after installation.

## Install in Claude Code

```bash
claude plugin marketplace add tian2-ai/sts-research-suite --scope user
claude plugin install sts-research-suite@sts-research-suite --scope user
```

Interactive equivalent:

```text
/plugin marketplace add tian2-ai/sts-research-suite
/plugin install sts-research-suite@sts-research-suite
```

Restart Claude Code after installation.

## Included

The repository contains 11 skills. See
`plugins/sts-research-suite/docs/SKILL-INVENTORY.md` and `AUDIT.md` for the exact inventory, source
fingerprints, audit corrections, and remaining season/corpus limits.

## Verify

```bash
python3 plugins/sts-research-suite/scripts/verify_package.py
python3 scripts/validate_marketplace.py
```

## License

MIT. See `LICENSE`.
