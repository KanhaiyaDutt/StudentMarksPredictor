# 🎓 StudentMarksPredictor

A Machine Learning project that predicts a student's exam score based on academic and lifestyle factors using regression models.

## 🌐 Live Demo

🔗 **Try the app:** https://studentmarkspredictor-6m37ezm3g9jiu5vgatsriz.streamlit.app/
## 🚀 Features

The model predicts exam scores using:

* 📚 Study Hours Per Day
* 🏫 Attendance Percentage
* 🧠 Mental Health Rating
* 💼 Part-Time Job Status
* 😴 Sleeping Hours

## 🛠 Tech Stack

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Scikit-Learn
* Streamlit

## 📊 Data Analysis

Exploratory Data Analysis (EDA) was performed to understand the relationship between features and exam performance.

### Key Findings

* Study Hours Per Day had the strongest correlation with Exam Score (**0.82**).
* Attendance Percentage also showed a positive relationship with exam performance.
* Scatter plots confirmed these trends.
* Box plots for categorical features provided limited separation between score distributions.

## 🤖 Model Training

### Preprocessing

* Label Encoding applied to **Part-Time Job** feature.
* No feature scaling was used.

### Training Setup

* Features Used: 5
* Train-Test Split: **80% / 20%**
* Hyperparameter tuning using **GridSearchCV**
* Multiple regression models were evaluated

### Best Model

🏆 **Linear Regression**

Selected after comparing model performance across multiple regression algorithms.

## 📈 Performance

| Metric   | Score |
| -------- | ----- |
| R² Score | 0.819 |
| RMSE     | 7.064 |

### Interpretation

* The model explains approximately **81.9%** of the variation in exam scores.
* Predictions are typically within **7 marks** of the actual score on average.

## 🌐 Streamlit Application

The trained model was deployed using Streamlit, allowing users to enter student information and receive real-time exam score predictions.

Run locally:

```bash
pip install -r requirements.txt
streamlit run app.py
```

## 📂 Project Structure

```text
StudentMarksPredictor/
├── Student_Dataset.csv
├── notebook.ipynb
├── best_model.pkl
├── app.py
├── requirements.txt
└── README.md
```

## 🔮 Future Improvements

* Collect larger datasets
* Add more student-related features
* Compare advanced ensemble models
* Deploy online using Streamlit Cloud
* Add feature importance visualizations

## 👨‍💻 Author

**Kanhaiya Dutt**

Machine Learning & Full-Stack Development Enthusiast
