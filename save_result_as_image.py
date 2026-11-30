from pathlib import Path

from PIL.ImageDraw import ImageDraw
from PIL.ImageFont import ImageFont
from autogen_core import Image

def save_result_as_image(result: str, output_path: Path) -> None:
    width = 1200
    padding = 64
    title = "HR Assistant Result"
    title_font = ImageFont.load_default(size=34)
    body_font = ImageFont.load_default(size=24)
    scratch = Image.new("RGB", (width, 1))
    measure = ImageDraw.Draw(scratch)
    max_text_width = width - 2 * padding

    lines = []
    for paragraph in result.splitlines():
        words = paragraph.split()
        if not words:
            lines.append("")
            continue

        line = words[0]
        for word in words[1:]:
            candidate = f"{line} {word}"
            if measure.textbbox((0, 0), candidate, font=body_font)[2] <= max_text_width:
                line = candidate
            else:
                lines.append(line)
                line = word
        lines.append(line)

    wrapped_result = "\n".join(lines)
    title_height = measure.textbbox((0, 0), title, font=title_font)[3]
    body_height = measure.multiline_textbbox(
        (0, 0), wrapped_result, font=body_font, spacing=10
    )[3]
    height = padding * 2 + title_height + 28 + body_height

    image = Image.new("RGB", (width, height), "#f2f5fa")
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle(
        (24, 24, width - 24, height - 24),
        radius=20,
        fill="#ffffff",
        outline="#d9e2f0",
        width=2,
    )
    draw.text((padding, padding), title, font=title_font, fill="#17365d")
    draw.multiline_text(
        (padding, padding + title_height + 28),
        wrapped_result,
        font=body_font,
        fill="#263238",
        spacing=10,
    )
    image.save(output_path)
