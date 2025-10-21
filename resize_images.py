from PIL import Image
import os

input_folder = "original_img"
output_folder = "assets"

if not os.path.exists(output_folder):
    os.makedirs(output_folder)

target_size = (80, 80)

for filename in os.listdir(input_folder):
    if filename.lower().endswith((".png", ".jpg", ".jpeg")):
        img_path = os.path.join(input_folder, filename)
        with Image.open(img_path) as img:
            resized_img = img.resize(target_size, Image.Resampling.LANCZOS)
            output_path = os.path.join(output_folder, filename)
            resized_img.save(output_path)
            print(f"Saved resized image: {output_path}")
            
