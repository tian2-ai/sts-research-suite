# Release validation

Run from the marketplace repository root:

```bash
python3 /path/to/plugin-creator/scripts/validate_plugin.py plugins/sts-research-suite
for skill in plugins/sts-research-suite/skills/*; do
  python3 /path/to/skill-creator/scripts/quick_validate.py "$skill"
done
claude plugin validate plugins/sts-research-suite --strict
python3 plugins/sts-research-suite/scripts/verify_package.py
```

Also parse both marketplace manifests, run every bundled Python script with a smoke-test input,
scan for secrets/private paths/dead local links, inspect the ZIP, and install/uninstall from a fresh
remote clone in both Codex and Claude Code. Release results are recorded after execution.
