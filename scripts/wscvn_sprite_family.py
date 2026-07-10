#!/usr/bin/env python3
from __future__ import annotations

from collections.abc import Iterable

from PIL import Image


Box = tuple[int, int, int, int]

DEFAULT_TALK_REGIONS: tuple[Box, ...] = ((38, 56, 59, 72),)
DEFAULT_BLINK_REGIONS: tuple[Box, ...] = (
    (28, 38, 45, 53),
    (51, 38, 68, 53),
)


def snap_channel(value: int) -> int:
    return max(0, min(255, round(value / 17) * 17))


def quantize_master(image: Image.Image, colors: int = 15) -> Image.Image:
    rgba = image.convert("RGBA")
    alpha = rgba.getchannel("A").point(lambda value: 255 if int(value) >= 96 else 0)
    matte = Image.new("RGB", rgba.size, (0, 0, 0))
    matte.paste(rgba.convert("RGB"), mask=alpha)
    quantized = matte.quantize(colors=colors, dither=Image.Dither.NONE).convert("RGB")
    quantized = quantized.point(lambda value: snap_channel(int(value)))
    out = quantized.convert("RGBA")
    out.putalpha(alpha)
    return out


def visible_palette(image: Image.Image) -> tuple[tuple[int, int, int], ...]:
    colors = {
        pixel[:3]
        for pixel in image.convert("RGBA").get_flattened_data()
        if pixel[3] > 0
    }
    if not colors:
        raise ValueError("Neutral sprite has no visible colors")
    return tuple(sorted(colors))


def nearest_color(
    color: tuple[int, int, int],
    palette: tuple[tuple[int, int, int], ...],
) -> tuple[int, int, int]:
    return min(
        palette,
        key=lambda candidate: sum((int(color[index]) - int(candidate[index])) ** 2 for index in range(3)),
    )


def copy_regions_with_locked_palette(
    master: Image.Image,
    variant: Image.Image,
    regions: Iterable[Box],
) -> Image.Image:
    if master.size != variant.size:
        raise ValueError(f"Sprite family size mismatch: {master.size} != {variant.size}")

    width, height = master.size
    master_pixels = list(master.convert("RGBA").get_flattened_data())
    variant_pixels = list(variant.convert("RGBA").get_flattened_data())
    palette = visible_palette(master)
    color_cache: dict[tuple[int, int, int], tuple[int, int, int]] = {}

    for left, top, right, bottom in regions:
        left = max(0, min(width, left))
        top = max(0, min(height, top))
        right = max(left, min(width, right))
        bottom = max(top, min(height, bottom))
        for y in range(top, bottom):
            for x in range(left, right):
                index = y * width + x
                base = master_pixels[index]
                source = variant_pixels[index]
                if base[3] == 0 or source[3] == 0:
                    continue
                source_rgb = source[:3]
                mapped = color_cache.get(source_rgb)
                if mapped is None:
                    mapped = nearest_color(source_rgb, palette)
                    color_cache[source_rgb] = mapped
                master_pixels[index] = (*mapped, base[3])

    out = Image.new("RGBA", master.size, (0, 0, 0, 0))
    out.putdata(master_pixels)
    return out


def build_locked_sprite_family(
    neutral: Image.Image,
    talk: Image.Image,
    blink: Image.Image,
    *,
    colors: int = 15,
    talk_regions: Iterable[Box] = DEFAULT_TALK_REGIONS,
    blink_regions: Iterable[Box] = DEFAULT_BLINK_REGIONS,
) -> dict[str, Image.Image]:
    if neutral.size != talk.size or neutral.size != blink.size:
        raise ValueError(
            f"Sprite family source size mismatch: neutral={neutral.size}, talk={talk.size}, blink={blink.size}"
        )
    master = quantize_master(neutral, colors=colors)
    return {
        "neutral": master,
        "talk": copy_regions_with_locked_palette(master, talk, talk_regions),
        "blink": copy_regions_with_locked_palette(master, blink, blink_regions),
    }
