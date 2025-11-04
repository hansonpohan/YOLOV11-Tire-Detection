# 🚗 YOLOv11 輪胎偵測專案

基於 YOLOv11 的輪胎物件偵測系統，包含模型訓練、評估和 Web 應用程式介面。

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![YOLOv11](https://img.shields.io/badge/YOLOv11-Ultralytics-green.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.0+-red.svg)

## 📋 目錄

- [專案簡介](#專案簡介)
- [功能特色](#功能特色)
- [專案結構](#專案結構)
- [環境需求](#環境需求)
- [安裝步驟](#安裝步驟)
- [使用方法](#使用方法)
- [資料集](#資料集)
- [訓練結果](#訓練結果)
- [Web 應用](#web-應用)
- [技術細節](#技術細節)

## 🎯 專案簡介

本專案使用 YOLOv11 深度學習模型進行輪胎物件偵測，適用於：

- 汽車輪胎自動識別
- 輪胎品質檢測
- 車輛檢查系統
- 工業自動化應用

## ✨ 功能特色

- ✅ **YOLOv11 模型訓練** - 使用最新的 YOLOv11s 架構
- ✅ **自動化評估** - 完整的模型性能評估指標
- ✅ **可視化結果** - 自動生成預測結果圖像
- ✅ **Web 介面** - 基於 Streamlit 的互動式介面
- ✅ **即時預測** - 上傳圖片即時顯示偵測結果
- ✅ **CPU 優化** - 針對 CPU 環境優化的配置

## 📁 專案結構

```
YOLOV11/
├── train.py              # 模型訓練主程式
├── app_streamlit.py      # Streamlit Web 應用
├── yolo11s.pt           # YOLOv11s 預訓練模型
├── yolo11n.pt           # YOLOv11n 預訓練模型（較小）
├── tire/                # 輪胎資料集
│   ├── data.yaml        # 資料集配置文件
│   ├── train/           # 訓練集
│   │   ├── images/      # 訓練圖像
│   │   └── labels/      # 訓練標籤
│   ├── valid/           # 驗證集
│   │   ├── images/      # 驗證圖像
│   │   └── labels/      # 驗證標籤
│   └── test/            # 測試集
│       ├── images/      # 測試圖像
│       └── labels/      # 測試標籤
└── runs/                # 訓練和預測結果
    ├── train/           # 訓練輸出
    │   └── yolov11_small_obj4/
    │       ├── weights/
    │       │   ├── best.pt      # 最佳模型
    │       │   └── last.pt      # 最後一次訓練
    │       ├── results.png      # 訓練曲線
    │       ├── confusion_matrix.png
    │       └── labels.jpg
    └── predict/         # 預測輸出
        └── test_results/
```

## 🔧 環境需求

- **Python**: 3.8 或更高版本
- **作業系統**: Windows / macOS / Linux
- **硬體**:
  - CPU: 建議 4 核心以上
  - RAM: 8GB 以上
  - GPU: (可選) NVIDIA GPU 用於加速訓練

## 📦 安裝步驟

### 1. Clone 專案

```bash
git clone <repository-url>
cd YOLOV11
```

### 2. 建立虛擬環境（推薦）

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. 安裝依賴套件

```bash
pip install ultralytics streamlit pillow torch torchvision
```

或使用 requirements.txt：

```bash
pip install -r requirements.txt
```

### 4. 驗證安裝

```bash
python -c "from ultralytics import YOLO; print('安裝成功！')"
```

## 🚀 使用方法

### 訓練模型

執行訓練腳本：

```bash
python train.py
```

**訓練參數說明**：

- `data`: 資料集配置文件路徑
- `epochs`: 訓練週期數（預設 10）
- `imgsz`: 輸入圖像大小（預設 640）
- `batch`: 批次大小（預設 8）
- `device`: 運算設備（`cpu` 或 `0` 表示 GPU）
- `patience`: Early stopping 耐心值（預設 30）

**訓練完成後會自動執行**：

1. 載入最佳模型
2. 在驗證集上評估
3. 在測試集上預測並可視化

### 查看訓練結果

訓練完成後，結果保存在 `runs/train/yolov11_small_obj/`：

- `weights/best.pt` - 最佳模型權重
- `results.png` - 訓練指標曲線（Loss、mAP、Precision、Recall）
- `confusion_matrix.png` - 混淆矩陣
- `labels.jpg` - 標籤分布圖

### 啟動 Web 應用

運行 Streamlit 應用：

```bash
streamlit run app_streamlit.py
```

應用會在瀏覽器中自動打開（預設 http://localhost:8501）

**使用步驟**：

1. 點擊 "瀏覽檔案" 上傳圖片
2. 支援格式：JPG, PNG, JPEG
3. 自動顯示偵測結果（帶邊界框和標籤）

## 📊 資料集

### 資料集資訊

- **類別數量**: 1（Tire - 輪胎）
- **訓練集**: 350 張圖像
- **驗證集**: 100 張圖像
- **測試集**: 約 30 張圖像
- **標註格式**: YOLO 格式（txt 文件）

### 資料集結構

```yaml
train: ../train/images
val: ../valid/images

nc: 1
names: ["Tire"]
```

## 📈 訓練結果

### 模型性能指標

訓練完成後會顯示以下指標：

- **mAP50**: 在 IoU=0.5 時的平均精度
- **mAP50-95**: 在 IoU=0.5:0.95 時的平均精度
- **Precision**: 精確率（預測為正例中實際為正例的比例）
- **Recall**: 召回率（實際正例中被正確預測的比例）

### 輸出示例

```
🎉 訓練完成！
============================================================

📊 正在驗證集上評估模型...

✅ mAP50: 0.XXXX
✅ mAP50-95: 0.XXXX
✅ Precision: 0.XXXX
✅ Recall: 0.XXXX

🔍 正在測試集上進行推論...

✨ 所有任務完成！
============================================================

📁 結果保存位置：
  - 訓練結果: runs/train/yolov11_small_obj/
  - 最佳模型: runs/train/yolov11_small_obj/weights/best.pt
  - 預測結果: runs/predict/test_results/
  - 可視化圖像: runs/predict/test_results/ (含邊界框的圖像)
```

## 🌐 Web 應用

### 功能說明

- **圖片上傳**: 支援拖曳或點擊上傳
- **即時偵測**: 自動執行物件偵測
- **結果顯示**: 在圖像上繪製邊界框和標籤
- **信心分數**: 顯示每個偵測物件的信心度

### 配置參數

在 `app_streamlit.py` 中可調整：

```python
model = YOLO("runs/train/yolov11_small_obj4/weights/best.pt")
results = model.predict(source=image, conf=0.25, save=False)
```

- `conf`: 信心閾值（0.25 = 25%）
- `save`: 是否保存結果圖像

## 🔬 技術細節

### YOLOv11 架構

- **版本**: YOLOv11s（Small）
- **參數量**: ~9.4M
- **FLOPs**: ~21.5 GFLOPs
- **優化**: 針對小物件偵測優化

### 訓練配置

```python
- 優化器: AdamW（自動選擇）
- 學習率: 0.002（自動）
- 動量: 0.9
- 權重衰減: 0.0005
- 數據增強: 隨機翻轉、HSV 調整、馬賽克
- Early Stopping: 30 epochs
```

### 預測配置

```python
- 信心閾值: 0.25
- IoU 閾值: 0.7
- 最大偵測數: 300
- 邊界框線寬: 2
```

## 🛠️ 進階使用

### 修改訓練參數

編輯 `train.py` 中的參數：

```python
model.train(
    epochs=50,          # 增加訓練週期
    imgsz=960,          # 提高圖像解析度
    batch=16,           # 增大批次（需要更多記憶體）
    device=0,           # 使用 GPU
)
```

### 使用不同模型

```python
# 更小、更快的模型
model = YOLO("yolo11n.pt")

# 更大、更準確的模型
model = YOLO("yolo11m.pt")  # Medium
model = YOLO("yolo11l.pt")  # Large
model = YOLO("yolo11x.pt")  # Extra Large
```

### 自訂資料集

1. 準備 YOLO 格式的資料集
2. 修改 `tire/data.yaml`：

```yaml
train: path/to/train/images
val: path/to/valid/images

nc: 2 # 類別數量
names: ["class1", "class2"] # 類別名稱
```

3. 執行訓練

## 🐛 常見問題

### Q: 訓練速度太慢？

**A**:

- 減少 `batch` 大小
- 降低 `imgsz`
- 減少 `workers` 數量
- 使用 GPU（將 `device="cpu"` 改為 `device=0`）

### Q: 記憶體不足？

**A**:

- 減少 `batch` 大小（例如改為 4 或 2）
- 降低圖像大小（例如 `imgsz=416`）
- 關閉其他程式

### Q: Streamlit 無法啟動？

**A**:

- 確認已安裝 `streamlit`：`pip install streamlit`
- 檢查模型路徑是否正確
- 確認端口 8501 未被占用

### Q: 偵測結果不準確？

**A**:

- 增加訓練週期數
- 檢查資料集品質和數量
- 調整信心閾值（`conf` 參數）
- 使用更大的模型（例如 yolo11m.pt）

## 📝 更新日誌

### v1.0.0 (2025-11-04)

- ✅ 初始版本
- ✅ YOLOv11 輪胎偵測模型
- ✅ 訓練腳本
- ✅ Streamlit Web 應用
- ✅ 完整的評估和可視化

## 👨‍💻 作者

- **開發者**: hansonpohan
- **GitHub**: [@hansonpohan](https://github.com/hansonpohan)

## 📄 授權

本專案採用 MIT 授權條款 - 詳見 [LICENSE](LICENSE) 文件

## 🙏 致謝

- [Ultralytics YOLOv11](https://github.com/ultralytics/ultralytics) - 物件偵測框架
- [Streamlit](https://streamlit.io/) - Web 應用框架
- [PyTorch](https://pytorch.org/) - 深度學習框架

## 📞 聯絡方式

如有任何問題或建議，歡迎：

- 提交 Issue
- 發送 Pull Request
- 聯絡作者

---

**⭐ 如果這個專案對你有幫助，請給個星星！**
