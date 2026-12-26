"""Check the skill and its public documentation without network access."""
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
skill = (root / "SKILL.md").read_text(encoding="utf-8")
header = skill.split("---\n", 2)
assert len(header) == 3 and not header[0] and header[2].strip()
assert re.search(r"^name: [a-z0-9-]+$", header[1], re.M)
assert re.search(r"^description: .+", header[1], re.M)
readme = (root / "README.md").read_text(encoding="utf-8")
assert "## English" in readme and "## Русский" in readme
assert readme.count("```mermaid") == 2
for path in re.findall(r"\]\(([^)]+)\)", readme):
    if not path.startswith(("#", "https://")):
        assert (root / path).is_file(), path
assert (root / "LICENSE").read_text(encoding="utf-8").startswith("MIT License")
print("PASS skill header, bilingual README, diagrams, local links and license")
