# Testence browser testing skills

Plan a Python browser test, write it with pytest and Playwright, and investigate a failed run. These four skills use [Testence](https://github.com/kiselas/testence). They contain instructions and reference files only, with no hooks, automatic server startup or bundled model.

## Install

Review [the skills](skills) before installing. Choose one client.

### GitHub Copilot CLI

```sh
copilot plugin marketplace add kiselas/testence-plugins
copilot plugin install testence-skills@testence
copilot plugin list
```

### Claude Code

```sh
claude plugin marketplace add kiselas/testence-plugins --scope local
claude plugin install testence-skills@testence --scope local
```

### Codex CLI

```sh
codex plugin marketplace add kiselas/testence-plugins
codex plugin add testence-skills@testence
```

### Cursor

The repository includes a [Cursor plugin manifest](.cursor-plugin/plugin.json). To use the skills in one project, copy the four directories under [skills](skills) into the project's `.cursor/skills/` directory. Check for existing skills with the same names first.

## Try it

| Skill | Example request |
| --- | --- |
| [testence-plan](skills/testence-plan/SKILL.md) | Plan a test for saving a profile. Check the UI and read the saved name through a fresh API request. Ask for the API contract first. |
| [testence-author](skills/testence-author/SKILL.md) | Turn this approved plan into a pytest test. Keep its claim IDs and expected values. |
| [testence-triage](skills/testence-triage/SKILL.md) | Review this sanitized failure pack. Which evidence distinguishes a missing save from an unstable locator? |
| [testence-repair](skills/testence-repair/SKILL.md) | Propose a minimal repair for this reviewed verdict and give me a targeted verification command. |

Planning can start from a requirement. Execution requires an authorized project and a Python environment with Testence. The current pack targets [0.1.0a4](https://pypi.org/project/testence/0.1.0a4/), an alpha release.

```sh
python -m pip install testence==0.1.0a4
python -m playwright install chromium
testence doctor
```

Use synthetic accounts and sanitize evidence before sharing it with an agent. Review proposed edits before applying them. A UI message alone cannot prove that a change persisted.

## Provenance

CI checks all skill files and the Apache license against [the pinned source](https://github.com/kiselas/testence/tree/v0.1.0a4/src/testence/agent/skills), compares client manifests and runs the same skill linter used for Awesome Copilot submissions.

[First test](https://github.com/kiselas/testence/blob/v0.1.0a4/docs/en/first-test.md) · [Report an issue](https://github.com/kiselas/testence-plugins/issues) · [Apache-2.0](LICENSE)
