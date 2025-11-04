from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression
import joblib, os

os.makedirs('output', exist_ok=True)

urls = [
 "http://example.com", "https://open.example.edu", "http://secure-bank.example.com",
 "http://login.example.com.verify-secure.com", "http://free-prize.example",
 "http://accounts.example.com"
]
labels = [0,0,0,1,1,0]

vec = CountVectorizer(analyzer='char', ngram_range=(2,4)).fit(urls)
X = vec.transform(urls)
clf = LogisticRegression(max_iter=300).fit(X, labels)
joblib.dump((vec, clf), 'output/model.joblib')

test_urls = [
    "https://open.example.edu",
    "http://login.bank.verify-update.com",
    "http://free-prize.example",
    "http://accounts.example.com"
]

with open('output/predictions.txt','w') as f:
    for u in test_urls:
        x = vec.transform([u])
        p = int(clf.predict(x)[0])
        f.write(f"{u} -> {'Suspicious' if p==1 else 'Benign'}\n")
print('Predictions written to output/predictions.txt')
