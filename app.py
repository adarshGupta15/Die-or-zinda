from fastapi import FastAPI
import pickle
import numpy as np

app = FastAPI()

# model load
model = pickle.load(open('model.pkl', 'rb'))

@app.get("/")
def home():
    return {"message": "Titanic ML API running 🚀"}

@app.post("/predict")
def predict(data: dict):
    features = np.array([
        data['Pclass'],
        data['Sex'],
        data['Age'],
        data['Fare'],
        data['Embarked'],
        data['Family']
    ]).reshape(1, -1)

    prediction = model.predict(features)

    return {"prediction": int(prediction[0])}