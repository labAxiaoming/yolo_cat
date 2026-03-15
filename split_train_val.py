import os
import shutil
import random

# 配置参数
train_rate = 0.80
image_dir = 'images'
label_dir = 'labels'

# 创建目录结构
def create_dirs():
    dirs = [
        os.path.join(image_dir, 'train'),
        os.path.join(image_dir, 'val'),
        os.path.join(label_dir, 'train'),
        os.path.join(label_dir, 'val')
    ]
    for dir_path in dirs:
        os.makedirs(dir_path, exist_ok=True)

def replace_img_ext_to_txt(filename, img_exts=None):
    if img_exts is None:
        img_exts = ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff']
    
    lower_name = filename.lower()
    for ext in img_exts:
        if lower_name.endswith(ext):
            # 保留文件名主体部分，加上 .txt
            return filename[:-len(ext)] + '.txt'
    return filename  # 如果不是图片扩展名，返回原字符串

def split_train_val():
    # 获取所有图片文件
    image_files = [f for f in os.listdir(image_dir) if os.path.isfile(os.path.join(image_dir, f))]
    
    # 打乱文件顺序
    random.shuffle(image_files)
    
    # 计算训练集和验证集的数量
    total_count = len(image_files)
    train_count = int(total_count * train_rate)
    
    print(f"Total images: {total_count}")
    print(f"Train images: {train_count}")
    print(f"Val images: {total_count - train_count}")
    
    # 拆分文件
    for i, img_file in enumerate(image_files):
        # 确定目标目录
        if i < train_count:
            target_image_dir = os.path.join(image_dir, 'train')
            target_label_dir = os.path.join(label_dir, 'train')
        else:
            target_image_dir = os.path.join(image_dir, 'val')
            target_label_dir = os.path.join(label_dir, 'val')
        
        # 移动图片文件
        src_image = os.path.join(image_dir, img_file)
        dst_image = os.path.join(target_image_dir, img_file)
        shutil.move(src_image, dst_image)
        print(f"Moved image: {img_file} to {target_image_dir}")
        
        # 移动对应的标签文件
        label_file = replace_img_ext_to_txt(img_file)
        src_label = os.path.join(label_dir, label_file)
        dst_label = os.path.join(target_label_dir, label_file)
        
        if os.path.exists(src_label):
            shutil.move(src_label, dst_label)
            print(f"Moved label: {label_file} to {target_label_dir}")
        else:
            print(f"Warning: Label file {label_file} not found for image {img_file}")

if __name__ == "__main__":
    create_dirs()
    split_train_val()
    print("\nSplit completed successfully!")