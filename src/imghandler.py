from PIL import Image
from typing import Dict, List
import os

class Imghandler:
    letter_dict: Dict[str, Image.Image]

    def __init__(self, img_dir: str):
        files = os.listdir(img_dir)
        self.letter_dict = {}

        for file in files :
            fpath = f"{img_dir}/{file}"
            if os.path.isfile(fpath):
                if os.path.splitext(fpath)[1] == ".png":
                    self.letter_dict[os.path.basename(fpath)[:-4]] = Image.open(fpath).convert('RGBA')

    def get_images(self, word:str) -> List[Image.Image] :
        output_images = []
        for letter in word:
            output_images.append(self.letter_dict[letter])
        
        return output_images
    
    def combine_images(self, imgs: List[Image.Image]) -> Image.Image:
        width = sum(img.width for img in imgs)
        height = max(img.height for img in imgs)

        composite = Image.new('RGBA', (width, height), (0,0,0,0))
        x = 0
        for img in imgs:
            composite.paste(img, (x, 0))
            x += img.width
        
        return composite
    
    def save_composite(self, composite: Image.Image, name: str):
        composite.save(name)