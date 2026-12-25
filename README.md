# AI Fitness Posture Assistant

An AI-powered fitness posture assistant using computer vision and machine learning to provide real-time exercise correction and post-workout posture evaluation.

> **Status:** Implementation is currently in progress.

---

## 📌 Project Objectives

- **Real-Time Posture Correction:** Track key body landmarks during workouts and provide instant visual and audio guidance when improper form is detected.
- **Form & Biomechanical Angle Analysis:** Accurately compute joint angles across various exercises to ensure safe and biomechanically sound repetitions.
- **Machine Learning Classification:** Classify exercise form (good vs. bad posture) using trained machine learning models.
- **Post-Workout Insights:** Generate detailed posture assessment reports, form consistency summaries, and performance metrics.
- **Injury Prevention:** Help users maintain proper skeletal alignment and form to minimize the risk of exercise-induced injuries.

---

## 🚀 Planned Features

- **Multi-Exercise Tracking:** Modular posture tracking support for squats, pushups, lunges, planks, and situps.
- **Pose Detection Backends:** Dual pose estimation support utilizing MediaPipe Pose and OpenPose detectors.
- **Real-Time Audio & Visual Feedback:** Instant onscreen visual alerts and natural text-to-speech voice prompts.
- **Repetition Counter & Form Scorer:** Automated repetition tracking paired with continuous posture quality evaluation.
- **Analytics & Report Generation:** Automated visual summaries, posture violation screenshots, and session reports.
- **Live Camera & Video Support:** Robust feed capture from live webcams as well as pre-recorded workout videos.

---

## 🛠️ Technology Stack

- **Language:** Python
- **Computer Vision:** OpenCV (`opencv-python`), MediaPipe
- **Scientific Computing & Machine Learning:** NumPy, Pandas, Scikit-Learn, SciPy, Joblib
- **Visualization:** Matplotlib
- **Voice Feedback:** Pyttsx3

---

## 📁 Project Structure

```
AI-Fitness-Posture-Assistant/
├── data/
│   ├── raw/
│   │   ├── good_posture/
│   │   └── bad_posture/
│   ├── processed/
│   └── dataset.csv
├── models/
│   ├── ridge_model.pkl
│   └── scaler.pkl
├── src/
│   ├── main.py
│   ├── detection/
│   ├── exercises/
│   ├── analysis/
│   ├── ml/
│   └── utils/
├── tests/
├── outputs/
│   ├── screenshots/
│   └── reports/
└── docs/
```

---

## ⚙️ Getting Started

```bash
# Clone the repository
git clone https://github.com/Shrinidhi-Koparde/AI-Fitness-Posture-Assistant.git
cd AI-Fitness-Posture-Assistant

# Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate  # On Windows

# Install initial dependencies
pip install -r requirements.txt
```

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
