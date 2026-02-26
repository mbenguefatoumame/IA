# train.py
import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score

# Charger dataset nettoyé
data = pd.read_csv("dataset_clean.csv")

X = data.iloc[:, :-1]  # 7 features
y = data.iloc[:, -1]   # target

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

models = {
    "RandomForest": RandomForestClassifier(),
    "KNN": KNeighborsClassifier(),
    "SVM": SVC(probability=True)
}

best_model = None
best_score = 0

for name, model in models.items():
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    score = accuracy_score(y_test, y_pred)
    print(f"{name} Accuracy: {score:.4f}")

    if score > best_score:
        best_score = score
        best_model = model

print("Best model:", best_model)
joblib.dump(best_model, "best_model.pkl")
print(" Meilleur modèle sauvegardé dans best_model.pkl")