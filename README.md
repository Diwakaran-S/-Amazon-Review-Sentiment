# 🛍️ Amazon Review Sentiment Analysis (NLP)

This project performs **Sentiment Analysis on Amazon Product Reviews** using **Natural Language Processing (NLP)** and **Machine Learning**.
The system analyzes customer reviews and classifies them as **Positive** or **Negative**, helping understand customer satisfaction automatically.

This project was built as part of a **30-Day AI Projects Challenge – Day 16**.

---

# 🎯 Project Objective

The goal of this project is to build a machine learning model that:

* Processes raw customer reviews
* Cleans and preprocesses the text
* Converts text into numerical features using **TF-IDF**
* Classifies sentiment using **Logistic Regression**

The model predicts whether a review expresses **positive or negative sentiment**.

---

# 🧠 Technologies Used

* Python
* Natural Language Processing (NLP)
* Scikit-Learn
* Pandas
* NumPy
* NLTK
* Joblib

---

# 📂 Project Structure

```
Day16_Amazon_Sentiment
│
├── dataset
│   └── amazon_reviews.csv
│
├── model
│   └── sentiment_model.pkl
│
├── utils
│   └── preprocess.py
│
├── train_model.py
├── predict_review.py
└── README.md
```

---

# 📊 Dataset

The dataset contains **Amazon product reviews** labeled with sentiment.

Example format:

```
review,sentiment
This product is amazing,positive
Worst purchase ever,negative
Very good quality,positive
Not worth the money,negative
```

The dataset is used to train the machine learning model.

---

# ⚙️ Installation

Clone the repository:

```
git clone https://github.com/yourusername/amazon-review-sentiment.git
cd amazon-review-sentiment
```

Install dependencies:

```
pip install pandas numpy scikit-learn nltk joblib
```

Download NLTK stopwords (automatically handled in code).

---

# 🧹 Text Preprocessing

The text preprocessing step includes:

* Converting text to lowercase
* Removing special characters
* Removing stopwords
* Tokenizing words

This prepares the text for machine learning.

Example:

```
Original Review:
"This product is very good and worth the money!"

Processed Review:
product good worth money
```

---

# 🤖 Model Training

Run the training script:

```
python train_model.py
```

This script will:

1. Load the dataset
2. Preprocess the reviews
3. Convert text to **TF-IDF vectors**
4. Train a **Logistic Regression classifier**
5. Save the trained model

Example output:

```
Model Accuracy: 0.90
Model saved successfully
```

The trained model is saved in:

```
model/sentiment_model.pkl
```

---

# 🔍 Predict Review Sentiment

Run the prediction script:

```
python predict_review.py
```

Example:

```
Enter Amazon Review:
This product is very good and worth the money

Sentiment: positive
```

Example:

```
Enter Amazon Review:
Worst product ever

Sentiment: negative
```

---

# 📈 Machine Learning Pipeline

The model pipeline includes:

1️⃣ Text Cleaning
2️⃣ TF-IDF Vectorization
3️⃣ Logistic Regression Classification

TF-IDF converts text into numerical features that represent the importance of words in reviews.

---

# 🚀 Example Predictions

| Review               | Predicted Sentiment |
| -------------------- | ------------------- |
| "Amazing product"    | Positive            |
| "Very bad quality"   | Negative            |
| "Highly recommended" | Positive            |
| "Waste of money"     | Negative            |

---

# 🔮 Future Improvements

Possible improvements for the project:

* Build a **Streamlit Web App**
* Add **Word Cloud Visualization**
* Use **Deep Learning (LSTM / BERT)**
* Perform **Aspect-Based Sentiment Analysis**
* Deploy the model using **Flask or FastAPI**

---

# 📌 Applications

Sentiment analysis is widely used for:

* Product review analysis
* Customer feedback analysis
* Social media monitoring
* Brand reputation management
* Market research

---

# 👨‍💻 Author

Developed as part of the **30-Day AI Projects Challenge**.

Project: **Day 16 – Amazon Review Sentiment Analysis**

---

# ⭐ Support

If you like this project:

⭐ Star the repository
🍴 Fork the project
📢 Share with others
