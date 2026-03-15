
# 猫猫检测器 - yolo 调包

# 准备数据


```
mkdir images # 用于放图片
mkdir xml # 设置 labelimg 中的 save dir
mkdir labels # xml2labels.py 输出的文件夹
```

- 准备带有目标的图片放在 images 文件夹
- 下载 labelimg 对 images 所有图片画框得到 xml 文件夹对应 images 中的图片和框信息
- 运行 ```python xml2labels.py``` 根据 xml 文件生成 labels 文件
- 运行 ```python split_data.py``` 拆分 train/val  images 和  labels 文件夹都需要拆分，格式如下所示
```
    images/
        train/   # 训练图片
        val/     # 验证图片
    labels/
        train/   # 训练标签（与图片同名，扩展名为.txt）
        val/     # 验证标签
```
- 修改 data.yaml 中 path,类别数量和名称

# 训练
- 运行 ```python train.py```

# 推理
- 运行 ```python infer.py```

# 效果
![](cat_result.png )

# 保存检测结果图片到视频
- 运行 ```python images_to_video.py```