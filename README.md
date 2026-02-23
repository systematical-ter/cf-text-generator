# CF Text Generator

Recreates the specified text using PNGs of the stage name (and character select) font from BBCF.

## Requirements:

The python package [Pillow](https://pillow.readthedocs.io/en/stable/index.html) .

I highly recommend using `uv` and just running `uv sync`, then running `uv run src/main.py` to use this script, because frankly imo `uv` is a great python venv tool.

## Usage:

```
usage: python3 src/main.py [-h] [--space_width SPACE_WIDTH] img_folder "text"

positional arguments:
  img_folder  Folder where letter images are found. (default: ./imgs)
  text        Text to write using the CF font.

options:
  -h, --help  show this help message and exit
  --space_width SPACE_WIDTH
                        Width of the space character. (Default: 30px)
```

## Current issues:

- [x] Can only support writing everything in capital letters (AKA no lower case, no numbers, no special characters).
    - Now has lowercase, numers, apostrophe, equals, and dash.
    - [ ] Still need to add a "SPACE =" option, like in Character Select.
- [x] Does not support spaces.
    - Now supports spaces.
- [ ] Claims it can be run using `cf-text-generator` in the help docs, but that is not correct.

## Examples:

![image](YUUKI=TERUMI.png)

![image](Systematical's&#32;Bullshit.png)

Just adding something to show a difference