import os
import json
import pandas as pd
import numpy as np
from pure_model import VeterinaryEnsembleModel

os.makedirs('models', exist_ok=True)

dataset_path = 'dataset/veterinary_dataset.csv'
if not os.path.exists(dataset_path):
    dataset_path = 'Veterinary-Disease-Prediction/dataset/veterinary_dataset.csv'

print(f"Loading dataset from {dataset_path}...")
df = pd.read_csv(dataset_path)

print(f"Dataset shape: {df.shape}")
print(f"Unique diseases: {df['Disease'].nunique()}")

# Train pure model
print("Training pure VeterinaryEnsembleModel (zero C/DLL dependencies)...")
model = VeterinaryEnsembleModel(n_estimators=7, max_depth=12)
model.fit(df)

preds = model.predict(df)
acc = float(np.mean(preds == df['Disease']) * 100.0)
print(f"Training Accuracy: {acc:.2f}%\n")

# Save model to JSON
model_path = 'models/vet_model.json'
model.save(model_path)
print(f"Model successfully saved to {model_path}")

# Also save to subfolder if exists
sub_model_path = 'Veterinary-Disease-Prediction/models/vet_model.json'
if os.path.exists('Veterinary-Disease-Prediction'):
    model.save(sub_model_path)

# Save metadata
metadata = {
    "accuracy": round(acc, 2),
    "classes": model.classes_,
    "features": model.features,
    "animals_supported": sorted(list(df['Animal'].unique())),
    "total_samples": len(df)
}

with open('models/model_metadata.json', 'w', encoding='utf-8') as f:
    json.dump(metadata, f, indent=4)
print("Metadata saved to models/model_metadata.json")
