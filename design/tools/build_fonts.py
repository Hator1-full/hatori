import json, re, shutil, sys
from pathlib import Path
src, out = Path(sys.argv[1]), Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
SUBSETS = ("latin", "latin-ext", "cyrillic", "cyrillic-ext")
blockre = re.compile(r"/\*\s*([\w-]+)\s*\*/\s*(@font-face\s*\{[^}]*\})", re.S)
allcss, index = [], []
for d in sorted(src.iterdir()):
    pkg = d / "package"
    meta = json.loads((pkg / "package.json").read_text())
    variable = meta["name"].startswith("@fontsource-variable/")
    slug = meta["name"].split("/")[1]
    if variable:
        cssfiles = ["wght.css", "wght-italic.css"]
    else:
        cssfiles = [f"{w}.css" for w in (300, 400, 500, 600, 700, 800, 900)] + ["400-italic.css", "700-italic.css"]
    fam_dir = out / slug
    blocks, family, subsets = [], None, set()
    for cf in cssfiles:
        p = pkg / cf
        if not p.exists():
            continue
        for name, block in blockre.findall(p.read_text()):
            sub = next((s for s in sorted(SUBSETS, key=len, reverse=True) if f"-{s}-" in name), None)
            if not sub:
                continue
            files = re.findall(r"url\(\./files/([^)]+)\)", block)
            fam_dir.mkdir(exist_ok=True)
            for f in files:
                shutil.copy(pkg / "files" / f, fam_dir / f)
            block = re.sub(r"url\(\./files/([^)]+\.woff2)\)\s*format\('woff2(?:-variations)?'\)(,\s*url\([^)]+\)\s*format\('woff'\))?",
                           lambda m: f"url(./{slug}/{m.group(1)}) format('woff2')", block)
            fam = re.search(r"font-family:\s*'([^']+)'", block).group(1)
            family = fam
            subsets.add(sub)
            blocks.append(f"/* {name} */\n{block}")
    if not blocks:
        continue
    for lic in pkg.glob("LICEN[SC]E*"):
        shutil.copy(lic, fam_dir / "LICENSE")
    (fam_dir / f"{slug}.css").write_text("\n".join(b.replace(f"./{slug}/", "./") for b in blocks) + "\n")
    allcss.extend(blocks)
    index.append({"family": family, "folder": slug, "variable": variable, "version": meta["version"],
                  "license": meta.get("license"), "cyrillic": "cyrillic" in subsets})
(out / "fonts.css").write_text("/* Все шрифты. Можно подключать и по одному: <folder>/<folder>.css */\n" + "\n".join(allcss) + "\n")
(out / "fonts.json").write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n")
for i in index: print(i)
