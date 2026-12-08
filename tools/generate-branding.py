"""Export the RackForge store artwork from the panel photograph."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "plugin/package"
TITLE = "RF-EQ"
ACCENT = "#92DAC1"
DARK = "#142721"


def make_icon():
    icon = Image.new("RGB", (512, 512), DARK)
    draw = ImageDraw.Draw(icon)
    draw.rounded_rectangle((23, 23, 489, 489), radius=77, outline=ACCENT, width=9)
    for x, height in zip((108, 165, 222, 279, 336, 393), (65, 115, 207, 238, 148, 86)):
        draw.rounded_rectangle((x - 12, 365 - height, x + 12, 365),
                               radius=10, fill=ACCENT)
    return icon


def main():
    output = PACKAGE / "branding"
    make_icon().save(output / "icon.png")
    source = Image.open(PACKAGE / "web" / "room-art.webp").convert("RGB")
    for filename, size, point in [
        ("banner.png", (1600, 400), 100),
        ("splash.png", (1920, 1080), 122),
    ]:
        art = ImageOps.fit(source, size, method=Image.Resampling.LANCZOS)
        font = ImageFont.truetype(str(Path(__file__).with_name("BarlowSemiCondensed-SemiBold.ttf")), point)
        draw = ImageDraw.Draw(art)
        x, y = size[0] // 16, size[1] // 2
        draw.line((x, y - point * .65, x + point * .6, y - point * .65), fill=ACCENT, width=5)
        draw.text((x, y + point * .04), TITLE, font=font, fill="#FFF3DD", anchor="lm",
                  stroke_width=1, stroke_fill=DARK)
        art.save(output / filename, optimize=True)


if __name__ == "__main__":
    main()
