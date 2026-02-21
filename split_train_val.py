
import os
import sys

train_rate = 0.80


fs = os.listdir('images')

os.system('mkdir -p images/train')
os.system('mkdir -p images/val')
os.system('mkdir -p labels/train')
os.system('mkdir -p labels/val')
# train_img = []
# val_img = []
# train_label = []
# val_label = []

def replace_img_ext_to_txt(filename, img_exts=None):
    if img_exts is None:
        img_exts = ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff']
    
    lower_name = filename.lower()
    for ext in img_exts:
        if lower_name.endswith(ext):
            # 保留文件名主体部分，加上 .txt
            return filename[:-len(ext)] + '.txt'
    return filename  # 如果不是图片扩展名，返回原字符串

for index, fi in enumerate(fs):
    if index <= len(fs) * train_rate:
        os.system(f'mv images/\"{fi}\" images/train/')
        os.system(f'mv labels/"{replace_img_ext_to_txt(fi)}" labels/train/{fi}')
    else:
        os.system(f'mv images/"{fi}" images/val/')
        os.system(f'mv labels/"{replace_img_ext_to_txt(fi)}" labels/val/')

    



