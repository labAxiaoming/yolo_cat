import os
import cv2
import numpy as np
from datetime import datetime
from PIL import Image, ImageDraw, ImageFont
import re

data_dir = 'detected_images'
output_video = 'output.mp4'
fps = 2

def parse_timestamp(filename):
    match = re.match(r'(\d+)_(\d+)_(\d+\.\d+)\.jpg', filename)
    if match:
        day = int(match.group(1))
        hour = int(match.group(2))
        timestamp = float(match.group(3))
        dt = datetime.fromtimestamp(timestamp)
        return day, hour, dt.minute, dt.month, dt.year
    return None, None, None, None, None

def get_font(size=40):
    font_paths = [
        "/usr/share/fonts/truetype/wqy/wqy-microhei.ttc",
        "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc",
        "/usr/share/fonts/truetype/droid/DroidSansFallbackFull.ttf",
        "/usr/share/fonts/truetype/noto/NotoSansCJK-Regular.ttc",
        "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    # sudo apt install fonts-wqy-microhei fonts-wqy-zenhei

    for font_path in font_paths:
        if os.path.exists(font_path):
            return ImageFont.truetype(font_path, size)
    return ImageFont.load_default()

def images_to_video():
    date_dirs = sorted([d for d in os.listdir(data_dir) if os.path.isdir(os.path.join(data_dir, d))])
    
    all_images = []
    for date_dir in date_dirs:
        date_path = os.path.join(data_dir, date_dir)
        images = sorted([f for f in os.listdir(date_path) if f.endswith('.jpg')])
        for img in images:
            all_images.append((date_path, img))
    
    if not all_images:
        print("No images found!")
        return
    
    first_img = cv2.imread(os.path.join(all_images[0][0], all_images[0][1]))
    height, width = first_img.shape[:2]
    
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(output_video, fourcc, fps, (width, height))
    
    font = get_font(40)
    
    for date_path, img_name in all_images:
        img_path = os.path.join(date_path, img_name)
        day, hour, minute, month, year = parse_timestamp(img_name)
        
        if day is not None:
            pil_img = Image.open(img_path)
            draw = ImageDraw.Draw(pil_img)
            
            time_text = f"{year}年{month}月{day:02d}日 {hour:02d}:{minute:02d}"
            
            text_bbox = draw.textbbox((0, 0), time_text, font=font)
            text_width = text_bbox[2] - text_bbox[0]
            text_height = text_bbox[3] - text_bbox[1]
            
            padding = 10
            x = padding
            y = padding
            
            draw.rectangle([x - 5, y - 5, x + text_width + 5, y + text_height + 5], fill=(0, 0, 0, 180))
            draw.text((x, y), time_text, fill=(255, 255, 255), font=font)
            
            img_array = np.array(pil_img)
            img_bgr = cv2.cvtColor(img_array, cv2.COLOR_RGB2BGR)
            
            out.write(img_bgr)
            print(f"Added: {img_name} -> {time_text}")
    
    out.release()
    print(f"\nVideo saved to: {output_video}")

if __name__ == "__main__":
    images_to_video()