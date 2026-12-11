"""Build the bilingual SDD plugin from the repository's skill sources."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

plugin = Path(__file__).resolve().parent
root = plugin.parent
if __name__ == "__main__":
    with ZipFile(root / "sdd-0.1.1.zip", "w", ZIP_DEFLATED) as archive:
        for name in ("plugin.json", ".codex-plugin/plugin.json"):
            archive.write(plugin / name, name)
        for name in ("LICENSE", "README.md", "README.ru.md", "PRIVACY.md", "TERMS.md", "AGENTS.md"):
            archive.write(root / name, name)
        for entry in sorted(root.glob("*/SKILL.md")):
            for path in sorted(entry.parent.rglob("*.md")):
                archive.write(path, "skills/" + path.relative_to(root).as_posix())
