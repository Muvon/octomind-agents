"""Measure how far apart chart colours stay for colour-blind readers.

Usage:
  uv run --with colour-science python palette_check.py "#0072B2,#E69F00,#009E73" [--surface "#FFFFFF"]

For normal vision and three simulated colour vision deficiencies (Machado,
Oliveira and Fernandes 2009, full severity) it prints the closest pair of
colours and its CIEDE2000 difference, next to the closest pair inside the
eight-colour Okabe-Ito palette. No standard sets how far apart chart colours
must be, so the closest pair that palette accepts is the floor.
It also prints each colour's WCAG contrast against the chart surface.
"""
import argparse
import itertools
import warnings

warnings.filterwarnings("ignore")  # colour-science warns about its optional plotting extras

import colour  # noqa: E402
import numpy as np  # noqa: E402

OKABE_ITO = ["#E69F00", "#56B4E9", "#009E73", "#F0E442", "#0072B2", "#D55E00", "#CC79A7", "#000000"]
DEFICIENCIES = {"deuteranopia": "Deuteranomaly", "protanopia": "Protanomaly", "tritanopia": "Tritanomaly"}
FULL_SEVERITY = 1.0
MARK_CONTRAST_MINIMUM = 3.0  # WCAG 2.2 SC 1.4.11 Non-text Contrast
LUMINANCE_WEIGHTS = np.array([0.2126, 0.7152, 0.0722])  # WCAG relative luminance


def srgb(hex_color):
    value = hex_color.strip().lstrip("#")
    if len(value) != 6:
        raise ValueError(f"not a six-digit hex colour: {hex_color!r}")
    return np.array([int(value[i:i + 2], 16) / 255 for i in (0, 2, 4)])


def simulate(rgb, deficiency):
    linear = colour.cctf_decoding(rgb, function="sRGB")
    matrix = colour.matrix_cvd_Machado2009(deficiency, FULL_SEVERITY)
    return colour.cctf_encoding(np.clip(matrix @ linear, 0, 1), function="sRGB")


def closest_pair(hex_colors, deficiency=None):
    lab = {}
    for hex_color in hex_colors:
        rgb = srgb(hex_color)
        if deficiency:
            rgb = simulate(rgb, deficiency)
        lab[hex_color] = colour.XYZ_to_Lab(colour.sRGB_to_XYZ(rgb))
    return min(
        (float(colour.delta_E(lab[a], lab[b], method="CIE 2000")), a, b)
        for a, b in itertools.combinations(hex_colors, 2)
    )


def contrast(hex_a, hex_b):
    luminance = sorted(
        float(colour.cctf_decoding(srgb(c), function="sRGB") @ LUMINANCE_WEIGHTS) for c in (hex_a, hex_b)
    )
    return (luminance[1] + 0.05) / (luminance[0] + 0.05)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("palette", help='comma-separated hex colours in series order, e.g. "#0072B2,#E69F00"')
    parser.add_argument("--surface", default="#FFFFFF", help="chart background colour (default: white)")
    args = parser.parse_args()

    palette = [c.strip() for c in args.palette.split(",") if c.strip()]
    if len(palette) < 2:
        parser.error("give at least two colours")
    if len(palette) > len(OKABE_ITO):
        print(f"{len(palette)} colours: more than the {len(OKABE_ITO)} of the reference palette; group or facet instead.")

    print(f"{'view':<14}{'closest pair':<22}{'dE2000':>8}{'floor':>8}")
    for view, deficiency in [("normal", None), *DEFICIENCIES.items()]:
        distance, a, b = closest_pair(palette, deficiency)
        floor = closest_pair(OKABE_ITO, deficiency)[0]
        note = "  below the floor: closer than the closest Okabe-Ito pair" if distance < floor else ""
        print(f"{view:<14}{a + ' ' + b:<22}{distance:>8.1f}{floor:>8.1f}{note}")

    print(f"\ncontrast against {args.surface}")
    for hex_color in palette:
        ratio = contrast(hex_color, args.surface)
        note = "" if ratio >= MARK_CONTRAST_MINIMUM else f"  below {MARK_CONTRAST_MINIMUM:.0f}:1, needs a visible label or an outline"
        print(f"{hex_color:<10}{ratio:>5.1f}:1{note}")


if __name__ == "__main__":
    main()
