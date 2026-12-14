from pathlib import Path
import json
import xml.etree.ElementTree as ET
root=Path(__file__).resolve().parents[1]
plan=json.loads((root/"docs/phases.json").read_text())
assert len(plan)==100 and [x["id"] for x in plan]==list(range(1,101))
for phase in plan:
    assert phase["status"] in {"implemented-unverified","planned","platform-gated"}
    for path in phase["evidence"]:
        assert (root/path).is_file(), path
icons=list((root/"assets/icons").glob("*.svg"))
assert len(icons)==12
for path in icons: ET.parse(path)
assert len(list((root/"labs").glob("*/README.md")))==12
assert len(list((root/"agents").glob("*.md")))==12
print("Repository structure validated: 100 phases, 12 labs, 12 agents, 12 SVG icons")
