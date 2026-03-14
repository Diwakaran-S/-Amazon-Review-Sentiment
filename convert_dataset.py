import pandas as pd

input_file = "test.ft.txt"
output_file = "amazon_reviews.csv"

reviews = []
sentiments = []

with open(input_file, "r", encoding="utf-8") as f:
    for line in f:

        parts = line.strip().split(" ", 1)

        label = parts[0]
        review = parts[1]

        if label == "__label__2":
            sentiment = "positive"
        else:
            sentiment = "negative"

        reviews.append(review)
        sentiments.append(sentiment)

df = pd.DataFrame({
    "review": reviews,
    "sentiment": sentiments
})

df.to_csv(output_file, index=False)

print("Dataset converted successfully!")
print("Saved as amazon_reviews.csv")