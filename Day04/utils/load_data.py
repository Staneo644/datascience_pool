import sys
import pandas as pd
from sklearn.model_selection import train_test_split

def load_data():

    if len(sys.argv) < 3:
        train_path = "../data/Train_knight.csv"
        test_path = "../data/Test_knight.csv"
    else:
        train_path = sys.argv[1]
        test_path = sys.argv[2]

    train_df = pd.read_csv(train_path)
    X_test = pd.read_csv(test_path)

    X_train = train_df.drop(columns=["knight"])
    y_train = train_df["knight"]

    X_train, X_val, y_train, y_val = train_test_split(
        X_train, y_train,
        test_size=0.3,
        random_state=42,
        stratify=y_train
    )
    return X_train, X_val, y_train, y_val, X_test