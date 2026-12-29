# Topic: 2.3.4 NLP basics
# Run: uv run stage-02/2.3.4-nlp-basics/review_sentiment.py
# Use case: classify hotel reviews as positive or negative (classic NLP pipeline)
# No API, no key needed. Needs: uv add scikit-learn

import re

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline

reviews = [
    ("The room was clean and the staff were very friendly", 1),
    ("Amazing breakfast and a lovely view from the balcony", 1),
    ("Great location, comfortable bed, will stay again", 1),
    ("Excellent service and spotless bathroom", 1),
    ("Loved the pool and the helpful reception team", 1),
    ("Very comfortable room, quiet and clean", 1),
    ("Friendly staff and delicious food", 1),
    ("Perfect stay, super clean and great value", 1),
    ("Wonderful experience, the manager was very helpful", 1),
    ("Beautiful hotel with a great breakfast", 1),
    ("Lovely rooms and a very kind staff", 1),
    ("Clean, quiet and great breakfast", 1),
    ("Helpful reception and comfortable bed", 1),
    ("Superb food and friendly service", 1),
    ("Spotless room and excellent value", 1),
    ("The room was dirty and smelled bad", 0),
    ("Rude staff and slow check in", 0),
    ("Terrible service, the AC did not work", 0),
    ("Noisy room and uncomfortable bed", 0),
    ("Worst stay ever, cold food and dirty towels", 0),
    ("Overpriced and the wifi was useless", 0),
    ("Staff ignored our complaint, very disappointing", 0),
    ("Bathroom was filthy and the lift was broken", 0),
    ("Bad experience, long wait and rude reception", 0),
    ("The bed was hard and the room was too noisy", 0),
    ("Dirty room and rude manager", 0),
    ("Horrible noise and a broken AC", 0),
    ("Staff were rude and the food was cold", 0),
    ("Uncomfortable bed and dirty bathroom", 0),
    ("Terrible stay, slow service and bad food", 0),
]
texts, labels = zip(*reviews)


def clean(text: str) -> str:
    """Basic NLP cleaning: lowercase, keep letters only, collapse spaces."""
    text = re.sub(r"[^a-z\s]", " ", text.lower())
    return re.sub(r"\s+", " ", text).strip()


print("Before:", texts[0])
print("After :", clean(texts[0]))

X_train, X_test, y_train, y_test = train_test_split(
    [clean(t) for t in texts], labels, test_size=0.3, random_state=0, stratify=labels
)

# TF-IDF turns text into numbers: common words get low weight, rare useful words high
model = make_pipeline(
    TfidfVectorizer(ngram_range=(1, 2), stop_words="english"),  # words and word pairs
    LogisticRegression(C=10, max_iter=1000),
)
model.fit(X_train, y_train)
print("Test accuracy:", round(model.score(X_test, y_test), 2))

for new in ["the staff was rude and the room was dirty", "lovely clean room and friendly team", "not good at all"]:
    p = model.predict_proba([clean(new)])[0][1]
    print(f"{new!r:48} -> positive probability {p:.2f}")

# Which words push the decision? Biggest positive and negative weights
vec, clf = model.named_steps["tfidfvectorizer"], model.named_steps["logisticregression"]
names = vec.get_feature_names_out()
order = clf.coef_[0].argsort()
print("Most negative words:", list(names[order[:4]]))
print("Most positive words:", list(names[order[-4:]]))
