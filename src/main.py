import argparse
from imghandler import Imghandler
from texthandler import TextHandler

def main(img_folder: str, text: str, space_width: int):
    th = TextHandler(text)
    imgh = Imghandler(img_folder, space_width)
    letters = imgh.get_images_list(th.names)
    word = imgh.combine_images(letters)
    imgh.save_composite(word, f"{text}.png")

parser = argparse.ArgumentParser("cf-text-generator")
parser.add_argument("img_folder", help="Folder where letter images are found. (default: ./imgs)")
parser.add_argument("text", help="Text to write using the CF font.")
parser.add_argument("--space_width", help="Width of the space character. (Default: 30px)", default=30, type=int)

if __name__ == "__main__":
    args = parser.parse_args()
    main(args.img_folder, args.text, int(args.space_width))
