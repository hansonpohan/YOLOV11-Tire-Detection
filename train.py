# train_yolov11.py
from ultralytics import YOLO

# 1️⃣ 載入模型
# 可選: "yolo11n.pt"、"yolo11s.pt"、"yolo11m.pt"、"yolo11l.pt"、"yolo11x.pt"
# 若使用 CPU 建議用 yolo11s.pt（小物件準確度較佳，仍能維持速度）
model = YOLO("yolo11s.pt")

# 2️⃣ 訓練設定
results = model.train(
    data="tire/data.yaml",     # ← 使用 tire 資料夾內的資料集設定檔
    epochs=10,                 # 訓練週期數
    imgsz=640,                 # 圖像大小（640 是預設，可改成 960 提升小物件精度）
    batch=8,                   # 批次大小 (CPU 建議 4~8, GPU 可更大)
    device="cpu",              # 若有 GPU 改成 device=0
    workers=2,                 # DataLoader 執行緒數
    patience=30,               # Early stopping 設定
    project="runs/train",      # 訓練結果輸出目錄
    name="yolov11_small_obj",  # 任務名稱
    verbose=True               # 顯示進度
)

print("\n" + "="*60)
print("🎉 訓練完成！")
print("="*60)

# 3️⃣ 載入訓練好的最佳模型
best_model = YOLO("runs/train/yolov11_small_obj4/weights/best.pt")

# 4️⃣ 在驗證集上評估模型
print("\n📊 正在驗證集上評估模型...")
metrics = best_model.val(data="tire/data.yaml")
print(f"\n✅ mAP50: {metrics.box.map50:.4f}")
print(f"✅ mAP50-95: {metrics.box.map:.4f}")
print(f"✅ Precision: {metrics.box.mp:.4f}")
print(f"✅ Recall: {metrics.box.mr:.4f}")

# 5️⃣ 在測試集上進行推論並可視化結果
print("\n🔍 正在測試集上進行推論...")
test_results = best_model.predict(
    source="tire/test/images",     # 測試圖像資料夾
    save=True,                      # 保存預測結果
    save_txt=True,                  # 保存標籤文件
    save_conf=True,                 # 保存信心分數
    conf=0.25,                      # 信心閾值
    project="runs/predict",         # 預測結果輸出目錄
    name="test_results",            # 任務名稱
    exist_ok=True,                  # 覆蓋現有結果
    line_width=2,                   # 邊界框線寬
    show_labels=True,               # 顯示標籤
    show_conf=True                  # 顯示信心分數
)

print("\n" + "="*60)
print("✨ 所有任務完成！")