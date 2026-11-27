import os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

os.makedirs('sample_images', exist_ok=True)

def create_normal_stool():
    img = Image.new("RGB", (300, 300), (220, 215, 205)) # floor/grass background
    draw = ImageDraw.Draw(img)
    # Add subtle ground texture
    np_img = np.array(img, dtype=np.uint8)
    noise = np.random.randint(-15, 15, np_img.shape, dtype=np.int16)
    np_img = np.clip(np_img.astype(np.int16) + noise, 0, 255).astype(np.uint8)
    img = Image.fromarray(np_img)
    draw = ImageDraw.Draw(img)

    # Formed brown log
    brown_main = (90, 55, 30)
    brown_shadow = (65, 38, 20)
    brown_highlight = (120, 75, 45)
    
    # Shadow
    draw.ellipse([80, 160, 225, 205], fill=(160, 155, 145))
    # Main segmented body
    draw.rounded_rectangle([90, 130, 215, 185], radius=25, fill=brown_main)
    draw.ellipse([85, 135, 130, 180], fill=brown_shadow)
    draw.ellipse([140, 135, 185, 180], fill=brown_main)
    draw.ellipse([175, 135, 220, 175], fill=brown_highlight)
    
    img = img.filter(ImageFilter.GaussianBlur(1.2))
    img.save('sample_images/normal_dog_stool.jpg', quality=95)
    print("Created normal_dog_stool.jpg")

def create_bloody_parvo_stool():
    img = Image.new("RGB", (300, 300), (210, 210, 205))
    draw = ImageDraw.Draw(img)
    
    # Irregular watery spreading puddle with dark red and burgundy
    red_blood = (165, 25, 25)
    dark_blood = (110, 15, 15)
    serous_fluid = (195, 80, 70)
    
    # Fluid puddle outline
    draw.ellipse([50, 80, 250, 230], fill=serous_fluid)
    draw.ellipse([70, 100, 230, 210], fill=red_blood)
    draw.polygon([(110, 90), (190, 95), (220, 170), (140, 220), (80, 160)], fill=dark_blood)
    draw.ellipse([120, 120, 190, 180], fill=(85, 10, 10))
    # Blood streaks
    draw.line([(80, 150), (130, 140)], fill=(200, 30, 30), width=4)
    draw.line([(150, 170), (210, 190)], fill=(180, 20, 20), width=5)
    draw.line([(120, 110), (170, 100)], fill=(220, 40, 40), width=3)
    
    # High fluid sheen
    draw.ellipse([135, 130, 155, 145], fill=(230, 180, 180))
    draw.ellipse([170, 145, 185, 155], fill=(240, 200, 200))
    
    img = img.filter(ImageFilter.GaussianBlur(2.0))
    img.save('sample_images/bloody_parvo_stool.jpg', quality=95)
    print("Created bloody_parvo_stool.jpg")

def create_watery_diarrhea_stool():
    img = Image.new("RGB", (300, 300), (225, 220, 215))
    draw = ImageDraw.Draw(img)
    
    liquid_yellow_brown = (175, 135, 60)
    liquid_pool = (195, 155, 75)
    dark_center = (140, 100, 40)
    
    draw.ellipse([45, 70, 255, 240], fill=liquid_pool)
    draw.ellipse([75, 100, 225, 210], fill=liquid_yellow_brown)
    draw.ellipse([110, 125, 190, 185], fill=dark_center)
    # Splash droplet satellites
    draw.ellipse([30, 120, 45, 135], fill=liquid_yellow_brown)
    draw.ellipse([250, 170, 268, 188], fill=liquid_yellow_brown)
    draw.ellipse([180, 50, 195, 65], fill=liquid_pool)
    
    img = img.filter(ImageFilter.GaussianBlur(2.5))
    img.save('sample_images/watery_diarrhea_stool.jpg', quality=95)
    print("Created watery_diarrhea_stool.jpg")

def create_melena_black_stool():
    img = Image.new("RGB", (300, 300), (215, 210, 205))
    draw = ImageDraw.Draw(img)
    
    tarry_black = (22, 20, 18)
    dark_charcoal = (38, 35, 30)
    
    draw.ellipse([60, 90, 240, 220], fill=(130, 125, 120)) # shadow
    draw.ellipse([70, 100, 230, 210], fill=dark_charcoal)
    draw.polygon([(90, 110), (180, 105), (220, 160), (160, 205), (100, 180)], fill=tarry_black)
    draw.ellipse([110, 120, 180, 170], fill=(12, 10, 10))
    
    # Glossy sheen of tarry digested blood
    draw.ellipse([130, 135, 145, 145], fill=(80, 80, 80))
    draw.ellipse([155, 145, 165, 152], fill=(95, 95, 95))
    
    img = img.filter(ImageFilter.GaussianBlur(1.8))
    img.save('sample_images/melena_black_stool.jpg', quality=95)
    print("Created melena_black_stool.jpg")

def create_yellow_giardia_stool():
    img = Image.new("RGB", (300, 300), (220, 220, 215))
    draw = ImageDraw.Draw(img)
    
    mustard_yellow = (210, 175, 45)
    soft_edge = (190, 155, 35)
    mucus_pale = (225, 200, 100)
    
    draw.ellipse([70, 90, 230, 220], fill=soft_edge)
    draw.ellipse([85, 105, 215, 205], fill=mustard_yellow)
    draw.ellipse([105, 120, 185, 180], fill=(175, 140, 25))
    # Mucus layer sheen
    draw.ellipse([110, 115, 150, 145], fill=mucus_pale)
    draw.ellipse([145, 140, 195, 175], fill=(235, 215, 130))
    
    img = img.filter(ImageFilter.GaussianBlur(1.8))
    img.save('sample_images/yellow_giardia_stool.jpg', quality=95)
    print("Created yellow_giardia_stool.jpg")

if __name__ == "__main__":
    create_normal_stool()
    create_bloody_parvo_stool()
    create_watery_diarrhea_stool()
    create_melena_black_stool()
    create_yellow_giardia_stool()
    print("All sample images generated successfully!")
