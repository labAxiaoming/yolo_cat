from ultralytics import YOLO
# import os

# 创建YOLO模型
def train_cat_detector():
    # 加载预训练模型（使用YOLOv8n，轻量级）
    model = YOLO('yolov8m.pt')  # 第一次会下载，也可以使用 yolov8n.pt yolov8s.pt, yolov8m.pt 等
    
    # 训练参数
    train_args = {
        'data': 'data.yaml',          # 数据集配置文件
        'epochs': 100,                # 训练轮数 
        'imgsz': 640,                 # 输入图片大小
        'batch': 4,                   # 批量大小
        'workers': 4,                 # 数据加载线程数
        'device': '0',                # 使用 'cpu' 或'cuda'或'0'或'0,1,2,3'
        'project': 'cat_detection',   # 保存结果的目录
        'name': 'exp1',               # 实验名称
        'exist_ok': True,             # 覆盖现有目录
        'save': True,                 # 保存模型
        'save_period': 10,            # 每10轮保存一次检查点
        'patience': 20,               # 早停轮数
    }
    
    # 开始训练
    results = model.train(**train_args)
    
    # 验证模型
    val_results = model.val()
    print(f"验证结果: {val_results}")
    
    return model

# 运行训练
if __name__ == "__main__":
    model = train_cat_detector()
    # 保存最终模型
    model.export(format='onnx')  # 可导出为ONNX格式
    
    
    