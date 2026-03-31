# 🚢 Titanic Survival Prediction API

This project is an end-to-end Machine Learning application that predicts whether a passenger would survive the Titanic disaster.

## 🔥 Features

* Data preprocessing and feature engineering
* Machine Learning model (Logistic Regression)
* Model evaluation (Accuracy, Confusion Matrix, Cross Validation)
* REST API using FastAPI
* Deployed on Render (Live API)

## 🚀 Live API

👉 https://die-or-zinda.onrender.com
👉 Swagger Docs: https://die-or-zinda.onrender.com/docs

## 🧠 Tech Stack

* Python
* Scikit-learn
* FastAPI
* NumPy
* Render (Deployment)

## 📊 Input Features

* Pclass (Passenger Class)
* Sex (0 = Male, 1 = Female)
* Age
* Fare
* Embarked (0 = S, 1 = C, 2 = Q)
* Family Size

## 📌 Example Request

```json
{
  "Pclass": 1,
  "Sex": 1,
  "Age": 25,
  "Fare": 50,
  "Embarked": 1,
  "Family": 1
}
```

## 📌 Example Response

```json
{
  "prediction": 1
}
```

## 📈 Model Performance

* Accuracy: ~82%
* Cross Validation Score: ~0.82

## 💡 Learnings

* End-to-end ML pipeline
* Feature engineering and data preprocessing
* Model evaluation techniques
* Building and deploying ML APIs

## 👨‍💻 Author

Adarsh Gupta
