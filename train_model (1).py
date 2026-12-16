"""EcoRoute AI - pelatihan dan evaluasi klasifikasi kelas emisi CO2.
Cara pakai: pip install pandas numpy scikit-learn
Unduh data: https://raw.githubusercontent.com/john-adeojo/open_datasets/main/CO2%20Emissions_Canada.csv  (simpan sebagai co2.csv)
Jalankan : python train_model.py
"""
import json
import numpy as np, pandas as pd
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, f1_score
from sklearn.model_selection import StratifiedGroupKFold, cross_validate
from sklearn.neighbors import KNeighborsClassifier
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

# 1. Pembersihan data
d = pd.read_csv('co2.csv').drop_duplicates()
d = d[d['Fuel Type'] != 'N'].reset_index(drop=True)
co = d['CO2 Emissions(g/km)']

# 2. Pembagian 80/20 per nama model (tidak ada model yang muncul di train dan test)
split = StratifiedGroupKFold(5, shuffle=True, random_state=42)
tr, te = next(split.split(d, pd.qcut(co, 3, labels=False), d.Vehicle))
q = np.quantile(co.iloc[tr], [1/3, 2/3])      # ambang kelas hanya dari data latih
y = np.digitize(co, q, right=True)            # 0 Rendah, 1 Sedang, 2 Tinggi

# 3. Fitur (konsumsi BBM sengaja TIDAK dipakai agar tidak terjadi data leakage)
types = sorted(d['Vehicle Type'].unique()); fuels = ['X', 'Z', 'D', 'E']; brands = sorted(d.Brand.unique())
awd = d.Vehicle.str.contains(r'AWD|4WD|4X4|4MATIC|QUATTRO|XDRIVE|ALL-WHEEL').astype(int)
hyb = d.Vehicle.str.contains('HYBRID').astype(int)
X = np.column_stack([d['Engine Size(L)'], d.Cylinders]
    + [(d['Fuel Type'] == f).astype(int) for f in fuels]
    + [(d['Vehicle Type'] == t).astype(int) for t in types]
    + [awd, hyb] + [(d.Brand == b).astype(int) for b in brands])

# 4. Perbandingan model
rf = RandomForestClassifier(60, max_depth=18, min_samples_leaf=1, max_features=0.3, random_state=42)
models = {'Baseline': DummyClassifier(),
    'Logistic Regression': make_pipeline(StandardScaler(), LogisticRegression(max_iter=3000)),
    'KNN (k=7)': make_pipeline(StandardScaler(), KNeighborsClassifier(7)),
    'Decision Tree': DecisionTreeClassifier(max_depth=10, min_samples_leaf=3, random_state=42),
    'Neural Network (MLP 32-16)': make_pipeline(StandardScaler(), MLPClassifier((32, 16), max_iter=1500, random_state=42)),
    'Random Forest': rf}
cv = StratifiedGroupKFold(5, shuffle=True, random_state=7)
for name, m in models.items():
    r = cross_validate(m, X[tr], y[tr], groups=d.Vehicle.iloc[tr], cv=cv, scoring=['accuracy'])
    p = m.fit(X[tr], y[tr]).predict(X[te])
    print(f"{name}: CV {r['test_accuracy'].mean():.4f} +- {r['test_accuracy'].std():.4f} | "
          f"test {accuracy_score(y[te], p):.4f} | macro-F1 {f1_score(y[te], p, average='macro'):.4f}")

# 5. Evaluasi model terpilih dan audit per kelompok
p = rf.predict(X[te])
print(confusion_matrix(y[te], p)); print(classification_report(y[te], p, digits=4))
t = d.iloc[te].assign(benar=p == y[te])
for col in ['Fuel Type', 'Vehicle Type', 'Brand']:
    print(t.groupby(col).benar.agg(['mean', 'count']).to_string())
acc = []
for seed in range(10):
    a, b = next(StratifiedGroupKFold(5, shuffle=True, random_state=seed).split(X, y, d.Vehicle))
    acc.append(RandomForestClassifier(**rf.get_params()).fit(X[a], y[a]).score(X[b], y[b]))
print('10 pembagian:', np.mean(acc), min(acc), max(acc))

# 6. Ekspor model ke JSON (dipakai oleh aplikasi web)
trees = []
for e in rf.estimators_:
    T = e.tree_; v = T.value[:, 0, :]; v = v / v.sum(1, keepdims=True)
    trees.append([[int(T.feature[i]), round(float(T.threshold[i]), 4), int(T.children_left[i]), int(T.children_right[i])]
                  if T.children_left[i] >= 0 else [round(float(a), 4) for a in v[i]] for i in range(T.node_count)])
med = [float(co.iloc[tr][y[tr] == c].median()) for c in range(3)]
json.dump({'brands': brands, 'med': med, 'q': q.tolist(), 'types': types, 'fuels': fuels, 'trees': trees},
          open('model.json', 'w'), separators=(',', ':'))
