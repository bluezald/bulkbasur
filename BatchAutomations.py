#!/usr/bin/env python3
import argparse
import os

try:
    from PIL import Image
except ImportError:
    Image = None

VIDEO_EXTENSIONS = (
    '.mp4', '.mov', '.avi', '.mkv', '.wmv', '.flv', '.webm',
    '.mpeg', '.mpg', '.m4v', '.3gp', '.3g2', '.ts', '.mts',
    '.m2ts', '.vob', '.divx'
)

IMAGE_EXTENSIONS = (
    '.jpg', '.jpeg', '.png', '.webp', '.bmp', '.gif', '.tif', '.tiff'
)


def get_video_files(directory):
    """Return video files in a directory, sorted by creation time."""
    files = [
        name for name in os.listdir(directory)
        if os.path.isfile(os.path.join(directory, name))
        and name.lower().endswith(VIDEO_EXTENSIONS)
    ]
    return sorted(files, key=lambda name: os.path.getctime(os.path.join(directory, name)))


def get_sorted_files(directory, sort_by='current'):
    """Return files sorted by the requested ordering."""
    files = [
        name for name in os.listdir(directory)
        if os.path.isfile(os.path.join(directory, name))
        and name.lower().endswith(VIDEO_EXTENSIONS)
    ]

    if sort_by == 'date':
        return sorted(files, key=lambda name: os.path.getctime(os.path.join(directory, name)))
    if sort_by == 'name':
        return sorted(files)
    if sort_by == 'current':
        return files

    raise ValueError(f"Unsupported sort order: {sort_by}")


def rename_videos(directory, prefix='', suffix='', start=1, sort_by='current'):
    """Rename each video file to a sequential numbered filename with optional prefix/suffix."""
    files = get_sorted_files(directory, sort_by)

    if not files:
        print(f'No video files found in {directory}')
        return

    for index, filename in enumerate(files, start=start):
        filepath = os.path.join(directory, filename)
        ext = os.path.splitext(filename)[1]
        base_name = os.path.splitext(filename)[0]
        new_filename = f'{prefix}{index}{suffix}{ext}'
        new_filepath = os.path.join(directory, new_filename)

        if filepath == new_filepath:
            continue

        os.rename(filepath, new_filepath)
        print(f'Renamed {filename} to {new_filename}')


def get_image_files(directory):
    """Return image files in the directory."""
    return [
        name for name in os.listdir(directory)
        if os.path.isfile(os.path.join(directory, name))
        and name.lower().endswith(IMAGE_EXTENSIONS)
    ]


def resize_images(directory, percent, output_dir=None):
    """Resize all images in a directory by the specified percentage."""
    if Image is None:
        raise SystemExit(
            'Image resizing requires Pillow. Install it with: pip install pillow'
        )

    if percent <= 0:
        raise SystemExit('Resize percentage must be greater than 0.')

    images = get_image_files(directory)
    if not images:
        print(f'No image files found in {directory}')
        return

    output_dir = output_dir or directory
    os.makedirs(output_dir, exist_ok=True)

    scale = percent / 100.0

    for filename in images:
        input_path = os.path.join(directory, filename)
        base_name, ext = os.path.splitext(filename)
        output_name = f'{base_name}_resized_{percent}pct{ext}'
        output_path = os.path.join(output_dir, output_name)

        with Image.open(input_path) as image:
            new_width = max(1, int(image.width * scale))
            new_height = max(1, int(image.height * scale))
            resized_image = image.resize((new_width, new_height), Image.Resampling.LANCZOS)
            resized_image.save(output_path)

        print(f'Resized {filename} to {output_name} ({new_width}x{new_height})')


def flip_images(directory, direction, output_dir=None):
    """Flip all images in a directory horizontally or vertically."""
    if Image is None:
        raise SystemExit(
            'Image flipping requires Pillow. Install it with: pip install pillow'
        )

    valid_directions = {'horizontal', 'vertical'}
    if direction not in valid_directions:
        raise SystemExit(f"Direction must be one of: {sorted(valid_directions)}")

    images = get_image_files(directory)
    if not images:
        print(f'No image files found in {directory}')
        return

    output_dir = output_dir or directory
    os.makedirs(output_dir, exist_ok=True)

    for filename in images:
        input_path = os.path.join(directory, filename)
        base_name, ext = os.path.splitext(filename)
        output_name = f'{base_name}_flipped_{direction}{ext}'
        output_path = os.path.join(output_dir, output_name)

        with Image.open(input_path) as image:
            if direction == 'horizontal':
                flipped_image = image.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
            else:
                flipped_image = image.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
            flipped_image.save(output_path)

        print(f'Flipped {filename} to {output_name} ({direction})')


def main():
    parser = argparse.ArgumentParser(
        description='Batch renaming, resizing, and flipping utilities for media files.'
    )
    parser.add_argument(
        'directory',
        nargs='?',
        default='.',
        help='Path to the folder containing the files (default: current folder)'
    )
    parser.add_argument(
        '--resize-percent',
        type=float,
        help='Resize all images in the folder by this percentage (e.g. 20 for smaller, 110 for larger)'
    )
    parser.add_argument(
        '--flip',
        choices=['horizontal', 'vertical'],
        help='Flip all images in the folder horizontally or vertically.'
    )
    parser.add_argument(
        '--prefix',
        default='',
        help='Optional prefix to add before the numbered sequence in renamed files.'
    )
    parser.add_argument(
        '--suffix',
        default='',
        help='Optional suffix to add after the numbered sequence in renamed files.'
    )
    parser.add_argument(
        '--start-at',
        type=int,
        default=1,
        help='Starting number for sequential renames.'
    )
    parser.add_argument(
        '--sort-by',
        choices=['current', 'date', 'name'],
        default='current',
        help='Order for renaming: current directory order, creation date, or filename.'
    )
    parser.add_argument(
        '--output-dir',
        help='Optional folder for resized or flipped images. Defaults to the source directory.'
    )
    args = parser.parse_args()

    directory = os.path.abspath(args.directory)

    if not os.path.isdir(directory):
        raise SystemExit(f'Directory does not exist: {directory}')

    if args.resize_percent is not None:
        resize_images(directory, args.resize_percent, args.output_dir)
        return

    if args.flip is not None:
        flip_images(directory, args.flip, args.output_dir)
        return

    rename_videos(
        directory,
        prefix=args.prefix,
        suffix=args.suffix,
        start=args.start_at,
        sort_by=args.sort_by,
    )


if __name__ == '__main__':
    main()
