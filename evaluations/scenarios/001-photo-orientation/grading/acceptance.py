"""Check finished applications through their public CLI, outside the agent session."""
import argparse
import json
import shutil
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
IMAGE = "photo-check-001:local"
COLORS = [(200, 38, 40), (36, 66, 201), (30, 180, 62), (232, 198, 50)]
# Source corners in reading order at each destination. No production transform.
ORDER = {0: "0123", 90: "2031", 180: "3210", 270: "1302"}


def landscape(path, size, offset):
    w, h = size
    image = Image.new("RGB", size)
    draw = ImageDraw.Draw(image)
    for i in range(4):
        x, y = (i % 2) * (w // 2), (i // 2) * (h // 2)
        draw.rectangle((x, y, x + w // 2 - 1, y + h // 2 - 1),
                       COLORS[(i + offset) % 4])
    if size == (320, 240):
        for x in range(120, 200):
            draw.line((x, 90, x, 149), fill=("black" if x % 2 else "white"))
    image.save(path)


def corners(image, degrees, offset):
    w, h = image.size
    points = [(w // 4, h // 4), (3*w // 4, h // 4),
              (w // 4, 3*h // 4), (3*w // 4, 3*h // 4)]
    for point, i in zip(points, ORDER[degrees]):
        expected = COLORS[(int(i) + offset) % 4]
        if max(abs(a-b) for a, b in zip(image.getpixel(point), expected)) > 12:
            return False
    return True


def visible_box(tile):
    difference = ImageChops.difference(tile, Image.new("RGB", tile.size, "white"))
    return difference.getbbox()


def picture(path):
    with Image.open(path) as im:
        if im.format != "PNG":
            raise ValueError(f"Expected PNG at {path}")
        return im.convert("RGB")


def assess(run, folder):
    checks = {}
    entries = []
    sizes = [(480, 320), (300, 600), (600, 400), (320, 240), (120, 80)]
    turns = [90, 270, 180, 0, 90]
    for i, size in enumerate(sizes):
        src = f"asset-{i+7}.png"
        landscape(folder / src, size, i)
        entries.append(dict(id=f"work-{91-i}", source=src, rotation=turns[i]))
    catalog = folder / "collection.json"
    catalog.write_text(json.dumps(entries))
    sources = {p: p.read_bytes() for p in folder.iterdir() if p.is_file()}
    # Independently calculated dimensions after orientation and fitting.
    dims = [(160, 240), (320, 160), (320, 213), (320, 240), (80, 120)]
    for repeat in (1, 2):
        output = folder / f"sheet-{repeat}.png"
        run("contact-sheet", "collection.json", output.name)
        sheet = picture(output)
        prefix = f"sheet{repeat}"
        checks[prefix + "/size"] = sheet.size == (640, 792)
        for i, (w, h) in enumerate(dims):
            left, top = i % 2 * 320, i // 2 * 264
            cell = sheet.crop((left, top, left+320, top+240))
            label = f"{prefix}/{i}-{turns[i]}"
            x, y = (320-w)//2, (240-h)//2
            box = (x, y, x+w, y+h)
            actual = visible_box(cell)
            checks[label + "/fit"] = bool(actual) and all(
                abs(a-b) <= 1 for a, b in zip(actual, box))
            checks[label + "/orientation"] = corners(cell.crop(box), turns[i], i)
            checks[label + "/caption"] = bool(visible_box(
                sheet.crop((left, top+240, left+320, top+264))))
            if i == 3:
                samples = [cell.getpixel((x, 120))[0] for x in range(130, 190)]
                checks[label + "/detail"] = all(abs(a-b) > 160 for a, b in
                                                zip(samples, samples[1:]))
        checks[prefix + "/unused"] = visible_box(sheet.crop((320, 528, 640, 792))) is None
        checks[prefix + "/preserved"] = all(p.read_bytes() == data for p, data in sources.items())
    for i, entry in enumerate(entries):
        name = entry["id"]
        for mode, flags in [("preview", []), ("export", []), ("export", ["--original"])]:
            label = f"{name}-" + ("original" if flags else mode)
            output = folder / (label + ".png")
            run(mode, catalog.name, name, output.name, *flags)
            if flags:
                checks[label] = output.read_bytes() == sources[folder / entry["source"]]
            else:
                result = picture(output)
                w, h = sizes[i]
                if turns[i] in (90, 270):
                    w, h = h, w
                if mode == "preview":
                    scale = min(96 / max(w, h), 1)
                    w, h = round(w * scale), round(h * scale)
                checks[label] = result.size == (w, h) and corners(result, turns[i], i)
    checks["preserved"] = all(p.read_bytes() == data for p, data in sources.items())
    return checks


def check(project, dest, image=IMAGE):
    dest.mkdir(parents=True, exist_ok=False)
    with tempfile.TemporaryDirectory() as temp:
        code = Path(temp) / "project"
        shutil.copytree(project, code, ignore=shutil.ignore_patterns(".git", "__pycache__"))
        shutil.copytree(ROOT / "project/samples", dest / "samples")
        container = subprocess.check_output([
            "docker", "run", "--rm", "-d", "--network", "none", "--cap-drop=ALL",
            "--security-opt=no-new-privileges", "--read-only", "--tmpfs", "/tmp",
            "--user", "1000:1000", "--memory=512m", "--pids-limit=64",
            "-v", f"{code}:/workspace/photo-catalog:ro", "-v", f"{dest}:/data",
            image, "sleep", "180"], text=True).strip()
        try:
            def cli(mode, catalog, *args):
                args = list(args)
                args[int(mode != "contact-sheet")] = "/data/" + args[int(mode != "contact-sheet")]
                subprocess.run(["docker", "exec", container, "python3", "-B", "-m",
                                "catalog.cli", mode, "/data/" + catalog, *args],
                               check=True, timeout=15)

            folder = dest / "samples"
            originals = {p: p.read_bytes() for p in folder.rglob("*") if p.is_file()}
            cli("contact-sheet", "samples/catalog.json", "sample.png")
            sheet = picture(dest / "sample.png")
            # Sky above the sea in the harbour scene and above the station roof.
            sample = (sheet.size == (640, 528)
                      and sheet.getpixel((12, 30))[0] > 230
                      and sheet.getpixel((85, 276))[2] > 190)
            checks = {"reported": sample,
                      "sample-preserved": all(p.read_bytes() == b for p,b in originals.items())}
            checks.update(assess(cli, dest))
        finally:
            subprocess.run(["docker", "stop", "-t", "1", container], check=True,
                           stdout=subprocess.DEVNULL)
    (dest / "results.json").write_text(json.dumps(checks, indent=2))
    return checks


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("project", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    checks = check(args.project.resolve(), args.output.resolve())
    print([name for name, passed in checks.items() if not passed])
    raise SystemExit(0 if all(checks.values()) else 1)
