# sleep_quality_prediction_AI_model
i built a machine learning model using XGBoost to predict a person’s sleep disorder category based on their lifestyle and physiological data. The model was trained on a structured dataset containing attributes like gender, age, sleep duration, stress level, BMI, blood pressure, heart rate, and daily steps.
Sleep Quality & Disorder Detection Model

A machine learning project that predicts sleep disorders based on lifestyle, health metrics, and physiological data. This model uses XGBoost, one of the most powerful ML algorithms for tabular data, and delivers high accuracy in classifying:

0 → Insomnia

1 → Sleep Apnea

2 → Healthy / No Sleep Disorder

🚀 Project Overview

This project analyzes a user’s sleep-related and health features to predict whether they suffer from a sleep disorder.
The dataset includes variables such as:

Gender

Age

Occupation

Sleep Duration

Quality of Sleep

Physical Activity Level

Stress Level

BMI Category

Blood Pressure (Systolic/Diastolic)

Heart Rate

Daily Steps

The model performs real-time prediction based on user input, making it suitable for health apps, AI assistants, and wellness monitoring systems.

🧠 Features
✔ Data Preprocessing

Label Encoding for categorical columns

Split the "Blood Pressure" column into Systolic and Diastolic

Type conversion and cleanup

✔ Model Training

Uses XGBClassifier from XGBoost

Trained with an 80/20 train-test split

Evaluated using:

Accuracy

Precision

Recall

F1-Score

ROC-AUC

✔ Real-Time Prediction

The script accepts user input and classifies the sleep condition as:

Insomnia

Sleep Apnea

Healthy Lifestyle

🛠️ Tech Stack

Python

NumPy

Pandas

Scikit-learn

XGBoost

📊 Model Pipeline

Load dataset

Clean & preprocess

Encode categorical features

Train XGBoost classifier

Evaluate performance

Accept real-time input & predict sleep disorder

📦 Installation
pip install numpy pandas scikit-learn xgboost

▶️ How to Run
python sleep_model.py


Enter the user inputs when prompted, and get immediate predictions.

📈 Example Output
Perfect: good Lifestyle


or

sorry: You Have Sleep Apnea


or

sorry: You Have Insomnia

🤝 Contribution

Feel free to fork the repository, add improvements, or open an issue.

📧 Contact

If you'd like to collaborate or discuss ML projects:
Sumit Kumar
