import pygame
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

class AssetManager:
    def __init__(self):
        self.cache = {}
        self.base_path = Path("assets")

    def load_career_assets(self, career):
        career_path = self.base_path / career
        assets = {}
        if not career_path.exists():
            career_path.mkdir(parents=True)

        for png_file in career_path.glob("*.png"):
            assets[png_file.stem] = pygame.image.load(str(png_file)).convert_alpha()

        self.cache[career] = assets
        return assets

    def get_asset(self, career, name):
        if career not in self.cache:
            self.load_career_assets(career)

        asset = self.cache[career].get(name)
        if asset is None:
            # Try to load if it exists on disk but wasn't in cache
            path = self.base_path / career / f"{name}.png"
            if path.exists():
                asset = pygame.image.load(str(path)).convert_alpha()
                self.cache[career][name] = asset
            else:
                # Last resort: placeholder
                asset = self.generate_placeholder(career, name)
                self.cache[career][name] = asset
        return asset

    def generate_placeholder(self, career, name, size=(256, 256)):
        """Generate a simple placeholder if asset is missing."""
        img = Image.new("RGBA", size, (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)

        color = (46, 80, 144) if career == "surgeon" else (28, 40, 51)

        # Draw a rounded rectangle
        draw.rounded_rectangle([10, 10, size[0]-10, size[1]-10], radius=20, fill=color, outline=(255, 255, 255), width=4)

        # Add text
        try:
            font = ImageFont.truetype("assets/fonts/Inter-Regular.ttf", 24)
        except:
            font = ImageFont.load_default()

        # Draw name
        text = name.replace("_", " ").title()
        bbox = draw.textbbox((0, 0), text, font=font)
        w, h = bbox[2] - bbox[0], bbox[3] - bbox[1]
        draw.text(((size[0]-w)//2, (size[1]-h)//2), text, font=font, fill=(255, 255, 255))

        path = self.base_path / career / f"{name}.png"
        if not path.parent.exists():
            path.parent.mkdir(parents=True)
        img.save(path)
        return pygame.image.load(str(path)).convert_alpha()
