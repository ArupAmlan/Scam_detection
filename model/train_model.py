import pandas as pd
import re
import joblib

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

data = pd.read_csv(r"E:\minor project\AI_Scam_Detector\dataset\spam.csv",encoding="latin-1")
data = data[['v1', 'v2']]
data.columns = ['label', 'message']
data['label'] = data['label'].map({'ham':0, 'spam':1})

def clean_text(text):
    text = text.lower()
    text = re.sub(r"http\S+|www\S+", "", text)
    text = re.sub(r"[^a-z\s]", "", text)
    return text

data['message'] = data['message'].apply(clean_text)

vectorizer = TfidfVectorizer(stop_words='english', max_features=3000)
x = vectorizer.fit_transform(data['message'])
y = data['label']

xtrain,xtest,ytrain,ytest = train_test_split(x,y, test_size=0.2, random_state= 42)

model = LogisticRegression(max_iter=1000)
model.fit(xtrain,ytrain)

ypred = model.predict(xtest)
print("Accuracy: ", accuracy_score(ytest,ypred))
print(classification_report(ytest, ypred))

joblib.dump(model, "scam_model.pkl")
joblib.dump(vectorizer, "vectorizer.pkl")