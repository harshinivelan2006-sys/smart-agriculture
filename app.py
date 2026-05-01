from model import predict_crop

print("🌱 Smart Agriculture AI")

n = float(input("Nitrogen: "))
p = float(input("Phosphorus: "))
k = float(input("Potassium: "))
temp = float(input("Temperature: "))
humidity = float(input("Humidity: "))
ph = float(input("pH: "))
rainfall = float(input("Rainfall: "))

crop = predict_crop(n, p, k, temp, humidity, ph, rainfall)

print("✅ Recommended Crop:", crop)