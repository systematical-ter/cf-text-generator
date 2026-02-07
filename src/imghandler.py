from PIL import Image
from typing import Dict, List
import os

class Imghandler:
    letter_dict: Dict[str, Image.Image]
    letter_height: int

    def __init__(self, img_dir: str, space_width: int = 30):
        files = os.listdir(img_dir)
        self.letter_dict = {}

        for file in files :
            fpath = f"{img_dir}/{file}"
            if os.path.isfile(fpath):
                if os.path.splitext(fpath)[1] == ".png":
                    self.letter_dict[os.path.basename(fpath)[:-4]] = Image.open(fpath).convert('RGBA')
                    self.letter_height = self.letter_dict[os.path.basename(fpath)[:-4]].height

        self.create_space(space_width)

    def create_space(self, width:int):
        self.letter_dict[' '] = Image.new('RGBA', (width, self.letter_height), (0,0,0,0))

    def get_images(self, word:str) -> List[Image.Image] :
        output_images = []
        for letter in word:
            output_images.append(self.letter_dict[letter])
        
        return output_images
    
    def get_images_list(self, names: List[str]) -> List[Image.Image] :
        output_images = []
        for name in names:
            output_images.append(self.letter_dict[name])
        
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