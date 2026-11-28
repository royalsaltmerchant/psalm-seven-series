"""Convert the supplied favicon artwork into browser icon formats; requires Pillow."""
from pathlib import Path
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parents[1]
source = Image.open(ROOT / "assets/icons/new-icon.png").convert("RGBA")
icon = ImageOps.fit(source, (512, 512), method=Image.Resampling.LANCZOS)
icon.save(ROOT / "favicon.ico", sizes=[(s, s) for s in (16, 32, 48, 64, 128, 256)])
folder = ROOT / "assets/icons"
folder.mkdir(exist_ok=True)
for name, size in (("favicon-32.png", 32), ("apple-touch-icon.png", 180),
                   ("icon-192.png", 192), ("icon-512.png", 512)):
    icon.resize((size, size), Image.Resampling.LANCZOS).save(folder / name)
