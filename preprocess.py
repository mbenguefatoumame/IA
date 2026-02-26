# preprocess.py
import pandas as pd

# Charger le dataset
data = pd.read_csv("dataset.csv")

# Nettoyage (exemple)
data.columns = [col.strip() for col in data.columns]  # enlever espaces autour des noms
data = data.dropna()  # supprimer lignes avec valeurs manquantes

# Sélectionner 7 features + target
features = [
    "AddressOfEntryPoint",
    "MajorLinkerVersion",
    "MajorImageVersion",
    "MajorOperatingSystemVersion", 
    "DllCharacteristics",
    "SizeOfStackReserve",
    "NumberOfSections"
]

target = "IfMalware"

data_clean = data[features + [target]]

# Sauvegarder le CSV nettoyé
data_clean.to_csv("dataset_clean.csv", index=False)
print("Dataset nettoyé sauvegardé dans dataset_clean.csv")