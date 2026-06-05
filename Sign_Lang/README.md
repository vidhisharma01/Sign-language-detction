# 🧠 Sign Language Detection using YOLOv11

This project uses Ultralytics' YOLOv11 model to detect and recognize sign language gestures in real-time using webcam input. It also includes a training pipeline using a dataset of labeled sign images.

---

## 📁 Project Contents

- `app.py` – Streamlit app for interactive sign detection via webcam or image input.
- `webcam.py`, `signlanguage.py` – Scripts to run real-time sign language detection using webcam.
- `SignLanguage.ipynb` – Google Colab notebook for training and evaluation.
- `best.pt` – Trained YOLOv11 model weights.
- `Sign_language_data.zip` – Zipped dataset used for training the model.
- `requirements.txt` – List of required Python libraries.
- `note.txt` – Declares that no database was used in the project.

---

## 📊 Dataset

- **Source:** (https://github.com/Astha2024/SignLangData/raw/refs/heads/main/Sign_Lang_owndata.zip)
- **Contents:** Images of hand signs with corresponding labels.
- **Format:** Pascal VOC-style directory with `/images/` and `/labels/` folders.
- **Usage:** Used to train a YOLOv11 model for gesture classification.

---

## 🚀 How to Use

### 1. Install dependencies
```bash
pip install -r requirements.txt
streamlit run app.py