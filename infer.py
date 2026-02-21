from ultralytics import YOLO
import cv2
from datetime import datetime
import os
import time


def detect_cats():
    # 加载训练好的模型
    model = YOLO('runs/detect/cat_detection/exp1/weights/best.pt')

    # ---------- 2. 时间限制器 ----------
    last_save_time = 0
    SAVE_INTERVAL = 60*30  # 0.5小时

    # # 单张图片检测
    # results = model('test.jpg',conf=0.89)

    # # 显示结果
    # for result in results:
    #     result.show()  # 显示带框的图片
    #     result.save('result.jpg')  # 保存结果

    #     # 打印检测到的猫
    #     boxes = result.boxes
    #     if boxes is not None:
    #         print(f"检测到 {len(boxes)} 只猫")
            
    #         for box in boxes:
    #             print(box.conf, type(box.conf[0]))
    #             print(f"置信度: {box.conf[0]:.2f}, 坐标: {box.xyxy[0]}")

    # 视频检测
    cap = cv2.VideoCapture(0)  # 摄像头
    # cap = cv2.VideoCapture('video.mp4')  # 视频文件

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        results = model(frame, conf=0.9)
        annotated_frame = results[0].plot()

        cv2.imshow('Cat Detection', annotated_frame)
        if len(results[0]) > 0:
            current_time = time.time()
            if current_time - last_save_time >= SAVE_INTERVAL:
                now = datetime.now()

                # --- 按日期创建子文件夹 ---
                date_str = now.strftime("%Y-%m-%d")          # 2026-02-11
                hour_day_str = now.strftime("%d_%H_%M")         # 11_14_30,   11号14:30
                save_dir = os.path.join("detected_images", date_str)
                os.makedirs(save_dir, exist_ok=True)

                # --- 保存路径 ---
                filename = os.path.join(save_dir, f"{hour_day_str}.jpg")
                cv2.imwrite(filename, annotated_frame)

                last_save_time = current_time

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cap.release()
    cv2.destroyAllWindows()

# 运行检测
detect_cats()