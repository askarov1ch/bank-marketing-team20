import hashlib
import sys
import numpy as np
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler
from engine import FILE, NUM, CAT, FLAGS, transform, pd, joblib, Path


def export(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != "d1513ec63b385506f7cfce9f2c5caa9fe99e7ba4e8c3fa264b3aaf0f849ed32d":
        raise ValueError("Use the original unmodified bank-full.csv")
    df = pd.read_csv(path, sep=";")
    raw = df.drop(columns=["duration", "y"])
    x = raw.copy()
    y = df.y.eq("yes").astype(int)
    x["was_contacted_before"] = x.pdays.ne(-1).astype(int)
    for k in FLAGS:
        x[k] = x[k].eq("yes").astype(int)
    x = pd.get_dummies(x, columns=CAT, drop_first=True)
    train, test, yt, actual = train_test_split(x, y, test_size=.2, random_state=42, stratify=y)
    scaler = StandardScaler().fit(train[NUM])
    for part in (train, test):
        part[NUM] = scaler.transform(part[NUM])
    model = KNeighborsClassifier(n_neighbors=5).fit(train, yt)
    pred = model.predict(test)
    scores = [round(float(f(actual, pred)), 3) for f in
              (accuracy_score, precision_score, recall_score, f1_score)]
    print(scores, "Week 4", [.887,.553,.197,.290])
    b = dict(model=model, scaler=scaler, features=list(x), scores=scores,
             limits={k:(int(df[k].min()), int(df[k].max())) for k in NUM},
             levels={k:sorted(df[k].unique()) for k in CAT+FLAGS})
    assert x.shape == (45211,42)
    for i in test.index[:50]:
        np.testing.assert_allclose(transform(raw.loc[i].to_dict(), b).to_numpy(float),
                                   test.loc[[i]].to_numpy(float))
    print(b["limits"], y[df.poutcome=="success"].mean())
    probs = model.predict_proba(test)[:,1]
    for p in (.2,.8):
        subset = raw.loc[test.index[probs==p]]
        print(subset[subset.poutcome.eq("success" if p>.5 else "unknown")].head(1).to_dict('records'))
    joblib.dump(b, FILE, compress=3)


if __name__ == "__main__":
    export(Path(sys.argv[1]))

