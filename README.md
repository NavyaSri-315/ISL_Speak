# 🤟 ISL Speak
### AI-Powered Indian Sign Language (ISL) to Text Translator

<p align="center">
  <b>Bridging the communication gap through Artificial Intelligence.</b>
</p>

---

## 📖 Overview

**ISL Speak** is an AI-powered real-time Indian Sign Language (ISL) recognition system that translates hand gestures into text using a standard webcam. The project aims to improve communication between deaf or hard-of-hearing individuals and people unfamiliar with sign language.

The system uses **MediaPipe** for hand landmark detection and a **Random Forest Classifier** to recognize ISL gestures in real time.

---

## ✨ Features

- 🎥 Real-time webcam-based gesture recognition
- ✋ Hand landmark detection using MediaPipe
- 🤖 Machine Learning-based gesture classification
- 📝 Instant sign-to-text conversion
- 💻 Lightweight and easy to use
- ⚡ Runs using only a laptop webcam (no additional hardware required)

---

## 🚀 Current Prototype

The current prototype supports **5 static one-handed Indian Sign Language gestures**:

- 👋 HELLO
- 🙋 MY
- 👩 MOM
- 📍 WHERE
- 🙏 SORRY

### 📊 Model Performance

- **Dataset Size:** 75 Samples
- **Machine Learning Model:** Random Forest Classifier
- **Accuracy:** **93.33%**

---

## 🏗️ System Architecture

```text
Webcam
   │
   ▼
MediaPipe Hand Detection
   │
   ▼
21 Hand Landmark Extraction
   │
   ▼
Feature Vector Generation
   │
   ▼
Random Forest Classifier
   │
   ▼
Text Output
```

---

## 🛠️ Tech Stack

| Category | Technology |
|----------|------------|
| Programming Language | Python |
| Computer Vision | OpenCV |
| Hand Tracking | MediaPipe Hands |
| Machine Learning | Scikit-learn |
| Data Processing | NumPy, Pandas |
| Model Storage | Joblib |
| Development Environment | Visual Studio Code |
| Platform | Windows 11 |

---

## 📂 Project Structure

```text
ISL-Speak/
│
├── collect_data.py
├── train_model.py
├── predict.py
├── sign_model.pkl
├── requirements.txt
├── README.md
│
├── dataset/
│   ├── HELLO/
│   ├── MY/
│   ├── MOM/
│   ├── WHERE/
│   └── SORRY/

```

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/ISL-Speak.git
```

Install the required libraries:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python predict.py
```


## 🌱 Future Improvements

- 📚 Support complete Indian Sign Language vocabulary
- 🤲 Two-hand gesture recognition
- 🎬 Dynamic gesture recognition
- 💬 Continuous sentence formation
- 🔊 Text-to-Speech integration
- 🌐 Web deployment using Streamlit
- 📱 Mobile application development

---

## 🎯 Project Impact

This project demonstrates how Artificial Intelligence and Computer Vision can be used to create accessible assistive technologies for the deaf and hard-of-hearing community. The proposed solution is scalable, affordable, and has the potential to be deployed in education, healthcare, customer service, and public communication.

---

## 👥 Team

**CODE SPARKS SSN**

- **Panigrahi Navya Sri** – Project Lead & UI/UX
- **Redrouthu Sahithi** – AI/ML Development
- **Nalamati Samhitha** – System Integration & Testing

**Institution:**  
Prasad V. Potluri Siddhartha Institute of Technology

---

## ⭐ Acknowledgements

- MediaPipe
- OpenCV
- Scikit-learn
- Python Community

---

<p align="center">
✨ <b>"Technology becomes truly powerful when it empowers everyone."</b> ✨
</p>
