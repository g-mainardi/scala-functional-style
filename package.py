"""Build the installable skill and a self-contained Markdown handout."""

import hashlib
import re
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

root = Path(__file__).resolve().parent
skill = root / "skills" / "scala-functional-style"
out = root / "dist"
out.mkdir(exist_ok=True)

entry = skill / "SKILL.md"
license_file = skill / "LICENSE"
if license_file.read_bytes() != (root / "LICENSE").read_bytes():
    raise SystemExit("The installed license must match the repository license")

header, separator, instructions = entry.read_text().partition("\n---\n")
if not separator or f"name: {skill.name}" not in header.splitlines():
    raise SystemExit("Check SKILL.md frontmatter and directory name")

# Keep the reading order of the links in SKILL.md.
links = re.findall(r"\]\((references/[a-z0-9-]+\.md)\)", instructions)
notes = [skill / link for link in links]
if not notes or sorted(notes) != sorted((skill / "references").glob("*.md")):
    raise SystemExit("Link each reference once from SKILL.md")

archive = out / f"{skill.name}.zip"
with ZipFile(archive, "w") as bundle:
    for source in [entry, *notes, license_file]:
        info = ZipInfo(source.relative_to(skill.parent).as_posix())
        info.external_attr = 0o100644 << 16
        bundle.writestr(info, source.read_bytes(), compress_type=ZIP_DEFLATED)

handout = out / f"{skill.name}.md"
body = re.sub(r"\[([^\]]+)\]\(references/[^)]+\)", r"**\1**", instructions.strip())
sections = [body]
for note in notes:
    # Nest the reference headings under the document title.
    sections.append(re.sub(r"^#", "##", note.read_text().strip(), flags=re.M))
sections.append("## License\n\n" + license_file.read_text().strip())
handout.write_text("\n\n".join(sections) + "\n")

with (out / "SHA256SUMS").open("w") as sums:
    for asset in (archive, handout):
        print(hashlib.sha256(asset.read_bytes()).hexdigest(), asset.name, sep="  ", file=sums)
