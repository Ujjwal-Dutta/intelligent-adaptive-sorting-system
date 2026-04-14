# 🧠 Intelligent Adaptive Sorting System

An AI-powered interactive sorting simulation built using **Streamlit** that tracks user performance and adapts difficulty levels using machine learning.

---

## 🚀 Live Demo

🔗 https://intelligent-adaptive-sorting-system-tq2ygocy5rnetwuzdesbfz.streamlit.app/

---

## 🚀 Features

- 🎮 **Interactive Sorting Simulation**
  - Select object types (Fruit, Shape, Animal)
  - Choose difficulty levels (Easy, Medium, Hard)

- ⏱ **Reaction Time Tracking**
  - Measures how quickly users complete sorting tasks

- ✅ **Performance Logging**
  - Stores results in a CSV file (`results.csv`)

- 🤖 **AI-Based Learning System**
  - Uses **Random Forest Classifier** to evaluate performance
  - Predicts correctness based on:
    - Object type
    - Reaction time
    - Difficulty level

- ⚙ **Adaptive Difficulty**
  - Suggests next difficulty level based on average reaction time

- 🧠 **Training Recommendations**
  - Beginner / Intermediate / Advanced suggestions based on accuracy

- 📊 **Data Visualization**
  - Reaction time distribution (Histogram)
  - Correct vs Incorrect predictions (Bar Chart)

---

## 🛠 Tech Stack

- **Frontend/UI:** Streamlit  
- **Backend:** Python  
- **Machine Learning:** Scikit-learn  
- **Data Handling:** Pandas, NumPy  
- **Visualization:** Matplotlib  

---

## 📁 Project Structure

```
├── app.py          # Main Streamlit application
├── results.csv     # Stores user performance data
└── README.md       # Project documentation
```

---

## ⚙ Installation & Setup

1. Clone the repository:
```bash
git clone <your-repo-link>
cd <your-project-folder>
```

2. Install dependencies:
```bash
pip install streamlit pandas numpy scikit-learn matplotlib
```

3. Run the application:
```bash
streamlit run app.py
```

---

## 🧪 How It Works

1. User selects:
   - Object type
   - Difficulty level  

2. User starts and finishes sorting → reaction time is recorded  

3. User marks whether sorting was correct  

4. Data is saved into `results.csv`  

5. After **6+ records**, the AI system activates:
   - Trains a **Random Forest model**
   - Calculates accuracy
   - Suggests next difficulty
   - Recommends training level  

---

## 📊 AI Logic

- **Model:** Random Forest Classifier  
- **Input Features:**
  - Object Type (encoded)
  - Reaction Time
  - Difficulty Level (encoded)

- **Output:**
  - Correct (1) or Incorrect (0)

---

## 🔮 Future Enhancements

- Add real-time object sorting UI (drag & drop)
- Integrate deep learning models for better prediction
- User authentication & profiles
- Cloud database integration
- Gamification (scores, levels, rewards)

---

## 📌 Requirements

- Python 3.8+
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- Matplotlib

---

## 👨‍💻 Author

Developed as an AI-based adaptive learning system project.
