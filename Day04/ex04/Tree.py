import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import plot_tree
from sklearn.metrics import f1_score
import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.load_data import load_data
from utils.write_result import write_result

X_tr, X_val, y_tr, y_val, X_test = load_data()

rf = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)

rf.fit(X_tr, y_tr)

preds = rf.predict(X_test)

write_result(preds, "Tree.txt")

train_preds = rf.predict(X_tr)
val_preds = rf.predict(X_val)
print("F1-score:", f1_score(y_tr, train_preds, average='weighted'))
print("Validation F1-score:", f1_score(y_val, val_preds, average='weighted'))


tree = rf.estimators_[0]

plt.figure(figsize=(20, 10))
plot_tree(
    tree,
    feature_names=X_tr.columns,
    class_names=rf.classes_,
    filled=True
)
plt.show()
