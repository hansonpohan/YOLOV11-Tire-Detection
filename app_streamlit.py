import streamlit as st
from ultralytics import YOLO
from PIL import Image

model = YOLO("runs/train/yolov11_small_obj4/weights/best.pt")

st.title("🖼️ AI 物件偵測 Demo")

uploaded_file = st.file_uploader("請上傳圖片", type=["jpg", "png", "jpeg"])
if uploaded_file:
    image = Image.open(uploaded_file)
    results = model.predict(source=image, conf=0.25, save=False)
    res_img = results[0].plot()  # 繪製結果
    st.image(res_img, caption="偵測結果", use_column_width=True)
