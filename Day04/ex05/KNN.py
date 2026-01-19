import sys
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import precision_score
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.write_result import write_result
from sklearn.model_selection import train_test_split
from utils.load_data import load_data

X_tr, X_val, y_tr, y_val, X_test = load_data()


k_values = range(1, 31)
precisions = []


for k in k_values:
    knn = KNeighborsClassifier(n_neighbors=k)
    knn.fit(X_tr, y_tr)
    preds = knn.predict(X_val)
    precision = precision_score(y_val, preds, average='weighted') * 100
    precisions.append(precision)

best_k = k_values[precisions.index(max(precisions))]
print(f"Best k value: {best_k} with precision: {max(precisions):.2f}%")

knn_best = KNeighborsClassifier(n_neighbors=best_k)
knn_best.fit(X_tr, y_tr)
y_test_pred = knn_best.predict(X_test)

print(f"Predictions on test set with k={best_k}:")
write_result(y_test_pred, "KNN.txt")  

plt.figure(figsize=(10, 6))
plt.plot(k_values, precisions)
plt.xlabel("k-value")
plt.ylabel("accuracy")
plt.show()
