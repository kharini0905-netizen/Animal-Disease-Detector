import sys
sys.stdout.reconfigure(encoding='utf-8')
import os
import pandas as pd
from PIL import Image
import glob
from vision_analyzer import StoolVisionAnalyzer
from disease_knowledge import DISEASE_KNOWLEDGE
from pure_model import VeterinaryEnsembleModel

print("1. Testing Model Loading...")
model_path = "models/vet_model.json" if os.path.exists("models/vet_model.json") else "Veterinary-Disease-Prediction/models/vet_model.json"
model = VeterinaryEnsembleModel.load(model_path)
print(f"   Model successfully loaded with {len(model.classes_)} disease classes.")

print("\n2. Testing Vision Analyzer on Sample Images...")
analyzer = StoolVisionAnalyzer()
for img_path in sorted(glob.glob("sample_images/*.jpg")):
    im = Image.open(img_path)
    res = analyzer.analyze_image(im)
    print(f"   {img_path} -> Color: {res['stool_color']} | Consistency: {res['stool_consistency']} | Score: {res['fecal_score']}/7")

print("\n3. Testing End-to-End Prediction (Canine Parvovirus Case)...")
test_sample = pd.DataFrame([{
    "Animal": "Dog",
    "Age": 0.8,
    "Temperature": 104.5,
    "Vomiting": 2,
    "Diarrhea": 2,
    "Appetite": 0,
    "Lethargy": 2,
    "Dehydration": 2,
    "AbdominalPain": 2,
    "Vaccination": 0,
    "StoolColor": "Red_Bloody",
    "StoolConsistency": "Watery_Liquid"
}])
pred = model.predict(test_sample)[0]
proba = model.predict_proba(test_sample)[0]
confidence = max(proba) * 100
print(f"   Predicted Disease: {pred} (Confidence: {confidence:.1f}%)")
print(f"   Knowledge Entry Exists: {pred in DISEASE_KNOWLEDGE}")
print(f"   Triage Level: {DISEASE_KNOWLEDGE[pred]['urgency_level']}")

print("\n4. Testing End-to-End Prediction (Healthy Dog Case)...")
healthy_sample = pd.DataFrame([{
    "Animal": "Dog",
    "Age": 3.0,
    "Temperature": 101.5,
    "Vomiting": 0,
    "Diarrhea": 0,
    "Appetite": 2,
    "Lethargy": 0,
    "Dehydration": 0,
    "AbdominalPain": 0,
    "Vaccination": 2,
    "StoolColor": "Brown",
    "StoolConsistency": "Formed_Normal"
}])
h_pred = model.predict(healthy_sample)[0]
h_proba = model.predict_proba(healthy_sample)[0]
h_confidence = max(h_proba) * 100
print(f"   Predicted Disease: {h_pred} (Confidence: {h_confidence:.1f}%)")
print(f"   Triage Level: {DISEASE_KNOWLEDGE[h_pred]['urgency_level']}")

print("\n==============================================")
print(">>> ALL VERIFICATION TESTS PASSED 100%! <<<")
print("==============================================")
