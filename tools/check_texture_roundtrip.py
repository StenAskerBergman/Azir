"""Compare source and DDS pixel channels, including color under zero alpha.

This checks file conversion only; it does not determine shader semantics.
Example: python -B tools/check_texture_roundtrip.py SOURCE.png TARGET.dds
"""
import argparse
from pathlib import Path

from PIL import Image, ImageChops, ImageStat


def compare(source: Path, target: Path):
    with Image.open(source) as image:
        a = image.convert('RGBA')
    with Image.open(target) as image:
        b = image.convert('RGBA')
    if a.size != b.size:
        raise ValueError(f'image dimensions differ: {a.size} vs {b.size}')
    difference = ImageChops.difference(a, b)
    mean = ImageStat.Stat(difference).mean
    maxima = [maximum for _, maximum in difference.getextrema()]
    # Report the region where discarding color under alpha would be visible.
    zero_alpha = a.getchannel('A').point(lambda value: 255 if value == 0 else 0)
    count = zero_alpha.histogram()[255]
    zero_mean = ImageStat.Stat(difference, zero_alpha).mean[:3] if count else None
    return a.size, mean, maxima, count, zero_mean


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('target', type=Path)
    parser.add_argument('--max-mean-rgb-error', type=float,
                        help='Fail if any whole-image mean RGB error exceeds this value (0–255).')
    args = parser.parse_args()
    try:
        size, mean, maxima, count, zero_mean = compare(args.source, args.target)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(f'Size: {size}; mean RGBA absolute error: {[round(x, 3) for x in mean]}; max: {maxima}')
    print(f'Zero-alpha pixels: {count}; mean RGB error there: '
          f'{[round(x, 3) for x in zero_mean] if zero_mean else "not applicable"}')
    print('Pixel comparison only; in-game material interpretation is unverified.')
    if args.max_mean_rgb_error is not None and max(mean[:3]) > args.max_mean_rgb_error:
        raise SystemExit('Mean RGB error exceeds threshold.')


if __name__ == '__main__':
    main()
