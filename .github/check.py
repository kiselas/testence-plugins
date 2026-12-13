import json
from pathlib import Path
from xml.etree import ElementTree


def read(name):
    return json.loads(Path(name).read_text(encoding="utf-8"))


plugin = read("plugin.json")
assert plugin["$schema"] == "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
assert plugin["name"] == "testence-skills"
for client in ["cursor", "claude"]:
    other = read(f".{client}-plugin/plugin.json")
    for field in ("version", "name", "description", "license", "author", "repository", "keywords"):
        assert plugin[field] == other[field], (field, client)

for path in [".agents/plugins/marketplace.json", ".claude-plugin/marketplace.json"]:
    market = read(path)
    assert market["name"] == "testence"
    assert [entry["name"] for entry in market["plugins"]] == [plugin["name"]]

interface = plugin["extensions"]["com.openai"]["interface"]
assert len(interface["shortDescription"]) <= 30
assert all(len(p) <= 128 for p in interface["defaultPrompt"])
for logo in (interface["logo"], interface["composerIcon"], read(".cursor-plugin/plugin.json")["logo"]):
    assert ElementTree.parse(logo).getroot().get("viewBox") == "0 0 128 128"

assert {s.parent.name for s in Path("skills").glob("*/SKILL.md")} == {
    "testence-plan", "testence-author", "testence-triage", "testence-repair"
}
