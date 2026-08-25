# Batch Media Utilities

This project includes a Python script for batch processing media files in a directory.

It can:
- rename video files with a sequence number
- add a prefix or suffix during rename
- sort by current order, filename, or file creation date
- resize images by percentage
- flip images horizontally or vertically

## Files

- `BatchAutomations.py` — main script

## Requirements

This script uses Pillow for some image operations.

Install it with:

```bash
pip install pillow
```

## Usage

Run the script from the terminal:

```bash
python3 BatchAutomations.py [directory] [options]
```

If you do not provide a directory, it uses the current working directory by default.

---

## Rename videos

### Basic sequential rename

```bash
python3 BatchAutomations.py /path/to/videos
```

Example output:

```text
1.mp4
2.mp4
3.mp4
```

### Add a prefix

```bash
python3 BatchAutomations.py /path/to/videos --prefix clip_
```

Example output:

```text
clip_1.mp4
clip_2.mp4
clip_3.mp4
```

### Add a suffix

```bash
python3 BatchAutomations.py /path/to/videos --suffix _final
```

Example output:

```text
1_final.mp4
2_final.mp4
3_final.mp4
```

### Start at a custom number

```bash
python3 BatchAutomations.py /path/to/videos --start-at 10
```

Example output:

```text
10.mp4
11.mp4
12.mp4
```

### Sort by creation date

```bash
python3 BatchAutomations.py /path/to/videos --sort-by date
```

This renames files from oldest to newest based on creation time.

### Sort by filename

```bash
python3 BatchAutomations.py /path/to/videos --sort-by name
```

This renames files alphabetically by filename.

### Combine options

```bash
python3 BatchAutomations.py /path/to/videos --prefix trip_ --suffix _edited --start-at 5 --sort-by date
```

Example output:

```text
trip_5_edited.mp4
trip_6_edited.mp4
trip_7_edited.mp4
```

---

## Resize images by percentage

### Shrink images to 20%

```bash
python3 BatchAutomations.py /path/to/images --resize-percent 20
```

### Enlarge images to 110%

```bash
python3 BatchAutomations.py /path/to/images --resize-percent 110
```

### Save resized images to a separate folder

```bash
python3 BatchAutomations.py /path/to/images --resize-percent 75 --output-dir /path/to/resized_images
```

The resized files will be created with names like:

```text
photo_resized_75pct.jpg
photo_resized_75pct.png
```

---

## Flip images

### Flip horizontally

```bash
python3 BatchAutomations.py /path/to/images --flip horizontal
```

### Flip vertically

```bash
python3 BatchAutomations.py /path/to/images --flip vertical
```

### Save flipped images to a separate folder

```bash
python3 BatchAutomations.py /path/to/images --flip horizontal --output-dir /path/to/flipped_images
```

The flipped files will be created with names like:

```text
photo_flipped_horizontal.jpg
photo_flipped_vertical.png
```

---

## Notes

- This script permanently renames or creates transformed copies of files in the target directory.
- Before running on a large folder, test it on a small sample set.
- If you use `--output-dir`, the transformed files are written there instead of the source folder.
- When no directory is provided, the script uses the current working directory.

## Example folder workflow

```bash
python3 BatchAutomations.py ~/Desktop/videos --prefix clip_ --sort-by date
python3 BatchAutomations.py ~/Desktop/photos --resize-percent 50 --output-dir ~/Desktop/photos_resized
python3 BatchAutomations.py ~/Desktop/photos --flip vertical --output-dir ~/Desktop/photos_flipped
```

This gives a simple way to organize folders, resize images, and prepare media assets in batches.
