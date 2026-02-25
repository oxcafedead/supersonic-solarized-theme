#!/usr/bin/env python3
import argparse

import toml

from conversion import match_theme_to_solarized

parser = argparse.ArgumentParser(
    description="Match a theme file to the Solarized color scheme."
)

source_theme_file = parser.add_argument(
    "theme_file",
    type=argparse.FileType("r"),
    help="Path to the theme file (TOML format).",
)
target_theme_file = parser.add_argument(
    "output_file",
    type=argparse.FileType("w"),
    help="Path to save the matched theme file (TOML format).",
)
args = parser.parse_args()

matches = match_theme_to_solarized(args.theme_file)
output_data = {
    "SupersonicTheme": {
        "Name": "Solarized",
        "Version": "0.1",
        "SupportsDark": "DarkColors" in matches,
        "SupportsLight": "LightColors" in matches,
    }
}
for mode, colors in matches.items():
    output_data[mode] = {}
    for key, info in colors.items():
        output_data[mode][key] = info["target_color"]
toml.dump(output_data, args.output_file)
