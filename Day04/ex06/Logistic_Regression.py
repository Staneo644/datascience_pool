import matplotlib.pyplot as plt
from sklearn.discriminant_analysis import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.load_data import load_data
from utils.write_result import write_result
scaler = StandardScaler()


X_tr, X_val, y_tr, y_val, X_test = load_data()
X_tr = scaler.fit_transform(X_tr)
X_val = scaler.transform(X_val)
X_test = scaler.transform(X_test)

lr = LogisticRegression(
    max_iter=1000,
    random_state=42,
    n_jobs=-1
)

lr.fit(X_tr, y_tr)

preds = lr.predict(X_test)
write_result(preds, "Logistic_Regression.txt")



train_preds = lr.predict(X_tr)
val_preds = lr.predict(X_val)

print("F1-score (train):", f1_score(y_tr, train_preds, average='weighted'))
print("F1-score (val)  :", f1_score(y_val, val_preds, average='weighted'))
