import pandas as pd
from sklearn.ensemble import RandomForestClassifier

data = pd.read_csv("Crop_recommendation.csv")

X = data.drop('label', axis=1)
y = data['label']

model = RandomForestClassifier()
model.fit(X, y)

def predict_crop(n, p, k, temp, humidity, ph, rainfall):
    return model.predict([[n, p, k, temp, humidity, ph, rainfall]])[0]