import math

import toml

from solarized import solarized_rgb


def hex_to_rgb(hex_color: str) -> tuple[int, int, int]:
    hex_color = hex_color.lstrip("#")
    if len(hex_color) == 6:
        r, g, b = hex_color[:2], hex_color[2:4], hex_color[4:6]
    elif len(hex_color) == 8:
        r, g, b = hex_color[:2], hex_color[2:4], hex_color[4:6]
    else:
        raise ValueError(f"Invalid hex color: {hex_color}")
    return int(r, 16), int(g, 16), int(b, 16)


def rgb_to_hex(rgb: tuple[int, int, int]) -> str:
    return "#{:02x}{:02x}{:02x}".format(*rgb)


def closest_sol_color(color: str) -> str:
    closest_color = None
    rgb = hex_to_rgb(color)
    min_dist = float("inf")
    for sol_key, sol_rgb in solarized_rgb.items():
        dist = math.sqrt(
            (rgb[0] - sol_rgb[0]) ** 2
            + (rgb[1] - sol_rgb[1]) ** 2
            + (rgb[2] - sol_rgb[2]) ** 2
        )
        if dist < min_dist:
            min_dist = dist
            closest_color = sol_rgb
    assert closest_color is not None
    if len(color) == 8:
        alpha = color[6:8]
        return rgb_to_hex(closest_color) + alpha
    return rgb_to_hex(closest_color)


def match_theme_to_solarized(theme_path):
    theme = toml.load(theme_path)
    results = {}
    for mode in ["DarkColors", "LightColors"]:
        if mode not in theme:
            continue
        results[mode] = {}
        for key, hex_color in theme[mode].items():
            target_color = closest_sol_color(hex_color)
            results[mode][key] = {
                "original_color": hex_color,
                "target_color": target_color,
            }
    return results
