import joblib

# Load trained model
model = joblib.load("model/sentiment_model.pkl")

while True:

    review = input("\nEnter Amazon Review: ")

    prediction = model.predict([review])[0]

    print("Sentiment:", prediction)