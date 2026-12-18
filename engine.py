from pathlib import Path
import joblib
import pandas as pd

FILE = Path(__file__).with_name("model.joblib")
NUM = "age balance day campaign pdays previous".split()
CAT = "job marital education contact month poutcome".split()
FLAGS = "default housing loan".split()


def load():
    b = joblib.load(FILE)
    if (len(b["features"]) != 42 or list(b["model"].feature_names_in_) != b["features"]
            or list(b["scaler"].feature_names_in_) != NUM or b["model"].n_neighbors != 5):
        raise ValueError("Incompatible model bundle")
    return b


def transform(row, b):
    if set(row) != set(NUM + CAT + FLAGS):
        raise ValueError("Expected exactly 15 fields")
    for k, (lo, hi) in b["limits"].items():
        if not lo <= row[k] <= hi or int(row[k]) != row[k]:
            raise ValueError(k)
    x = pd.DataFrame([row])
    for k, values in b["levels"].items():
        if row[k] not in values:
            raise ValueError(k)
        x[k] = pd.Categorical(x[k], categories=values)
    x["was_contacted_before"] = int(row["pdays"] != -1)
    for k in FLAGS:
        x[k] = (x[k] == "yes").astype(int)
    x = pd.get_dummies(x, columns=CAT, drop_first=True)[b["features"]]
    x[NUM] = b["scaler"].transform(x[NUM])
    return x


def predict(row, b):
    x = transform(row, b)
    m = b["model"]
    return int(m.predict(x)[0]), float(m.predict_proba(x)[0, list(m.classes_).index(1)])
