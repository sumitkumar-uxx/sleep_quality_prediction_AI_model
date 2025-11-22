import pandas as pd 
import numpy as np 
from sklearn.model_selection import train_test_split
from xgboost import XGBClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import accuracy_score , precision_score, f1_score ,recall_score
from sklearn.metrics import roc_auc_score
from sklearn.preprocessing import  LabelEncoder

files = pd.read_csv(r"C:\Users\sumit\OneDrive\Documents\sleep.csv")
new =  pd.DataFrame(files)
print(new.iloc[70:120])
encode = LabelEncoder()
new["Gender"]=encode.fit_transform(new["Gender"])
new["Occupation"]=encode.fit_transform(new["Occupation"])
new["BMI Category"]=encode.fit_transform(new["BMI Category"])
new["Sleep Disorder"]=encode.fit_transform(new["Sleep Disorder"])
print(new.iloc[70:120])
new[["Systolic","Diastolic"]] = new["Blood Pressure"].str.split("/",expand=True)
new[["Systolic","Diastolic"]] = new[["Systolic","Diastolic"]].astype(int)

inputs = new[["Gender","Age","Occupation","Sleep Duration","Quality of Sleep","Physical Activity Level","Stress Level","BMI Category","Systolic","Diastolic","Heart Rate","Daily Steps"]]
output = new["Sleep Disorder"]

X_train, X_test, y_train, y_test = train_test_split(inputs, output, test_size=0.2, random_state=42)

algo = XGBClassifier()
algo.fit(X_train,y_train)
print("accuracy",accuracy_score(y_test,))
gender = int(input("enter your gender:"))
age =  int(input("enter your age:"))
occupation = float(input("enter your Occupation:"))
sleepdu = float(input("enter your sleep duration:"))
sleepqu = float(input("enter your sleep quality:"))
phycialadct = float(input("enter your physical activity leval:"))
StressLevel = float(input("inter your Stress Level:"))
BMICategory  = float(input("enter your BMI Category:"))
Systolic = float(input("enter your Systolic:"))
Diastolic =  float(input("enter your Diastolic:"))
heartrate = float(input("enter youyr heart rate"))
dailystep = float(input("enter your daily steps:"))

result = algo.predict([[gender,age,occupation,sleepdu,sleepqu,phycialadct,StressLevel,BMICategory,Systolic,Diastolic,heartrate,dailystep]])

if result == 2:
    print("Perfect: good Lifestyle")
else:
    pass
if result == 1:
    print("sorry: You Have Sleep Apnea")
else:
    pass
if result == 0:
    print("sorry: You Have Insomnia")
else:
    pass
