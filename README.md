# 🐾 VetScan AI: Multi-Modal Veterinary Disease & Fecal Diagnostics System

An AI-powered veterinary clinical decision support web application that predicts animal diseases by combining **clinical patient symptoms** with **computer vision analysis of stool / poop photographs**.

Designed for veterinary clinics, animal hospitals, livestock farmers, and pet owners.

---

## ⚡ Quick Start (How to Run)

### Method 1: One-Click Launcher (Easiest)
Simply double-click:
```
run_app.bat
```
This automatically starts the web application in your default browser at **`http://localhost:8501`**.

### Method 2: Command Line (PowerShell)
```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

---

## 🚀 Key Modules & Capabilities

1. **Animal Clinical Details & Symptoms Input**:
   - **Supported Animal Species**: Dogs, Cats, Cows, Goats, Horses, Sheep.
   - **Live Species Vitals Checking**: Evaluates body temperature against species baselines (flags fever, hypothermia, or normal).
   - **Comprehensive Clinical Checklist**: Vomiting severity, diarrhea history, appetite loss, lethargy, dehydration skin tenting, abdominal guarding/pain, and vaccination status.

2. **Poop / Fecal Computer Vision Engine ([`vision_analyzer.py`](file:///c:/Users/Admin/OneDrive/Desktop/Harini's%20Pro/Veterinary-Disease-Prediction/vision_analyzer.py))**:
   - **Automatic Background Segmentation**: Isolates feces from background surfaces (floors, pee-pads, grass, tiles).
   - **Purina / Bristol Fecal Consistency Scoring (Scores 1 to 7)**: Quantifies formed solid logs vs. soft vs. unformed watery diarrhea.
   - **Hue & Color Spectrum Classification**:
     - 🚨 **Hemorrhagic / Blood** (Hematochezia - Lower GI bleed, Parvovirus, HGE alert)
     - ⚠️ **Black / Melena** (Upper GI bleed / gastric ulcers)
     - 🟡 **Mustard Yellow / Greasy** (Steatorrhea, Giardiasis, malabsorption)
     - 🟢 **Greenish Stool** (Hypermotility, plant/toxin ingestion)
     - ⚪ **Pale / Clay-colored** (Biliary or hepatic impairment)
     - 🟤 **Normal Brown** (Standard fecal stercobilin)
   - **Mucus & Fluid Sheen Detection**: Detects surface glistening indicative of colonic inflammation.

3. **Multimodal Machine Learning Ensemble ([`models/vet_model.pkl`](file:///c:/Users/Admin/OneDrive/Desktop/Harini's%20Pro/Veterinary-Disease-Prediction/models/vet_model.pkl))**:
   - Soft Voting Ensemble (`RandomForestClassifier` + `GradientBoostingClassifier`) trained on a 455-sample multi-class clinical dataset.
   - Outputs primary disease prediction, confidence score (%), and full probability distribution across all conditions.

4. **Emergency Triage & Clinical Guidance ([`disease_knowledge.py`](file:///c:/Users/Admin/OneDrive/Desktop/Harini's%20Pro/Veterinary-Disease-Prediction/disease_knowledge.py))**:
   - Color-coded triage (🚨 **Critical Emergency**, ⚠️ **High Urgency**, 🟡 **Moderate Risk**, 🟢 **Healthy / Normal**).
   - Immediate first-aid **Do's** and critical **Don'ts** (including warnings against toxic human medications like Paracetamol/Ibuprofen).
   - Expected veterinary hospital diagnostic tests (SNAP antigen tests, CBC, fecal flotation).
   - Standard clinical treatment protocols.
   - Downloadable formatted clinical diagnostic report (`.txt`).

5. **Optional Google Gemini Vision AI Consultation**:
   - Enter your Gemini API key in the sidebar for an AI veterinary gastroenterologist second opinion.

6. **Interactive Test Sample Presets ([`sample_images/`](file:///c:/Users/Admin/OneDrive/Desktop/Harini's%20Pro/Veterinary-Disease-Prediction/sample_images/))**:
   - Built-in sample images for 1-click testing:
     - 🚨 Canine Parvovirus Bloody Diarrhea
     - ⚠️ Upper GI Bleed / Melena (Tarry Black)
     - 🟢 Healthy Normal Dog Stool (Formed Brown)
     - ⚠️ Watery Diarrhea Puddle (Bacterial Enteritis)
     - 🟡 Giardiasis (Mustard Yellow Mucus Stool)

---

## 🩺 Supported Disease Categories
- **Canine Parvovirus (CPV)**
- **Feline Panleukopenia (FPV)**
- **Acute Hemorrhagic Diarrhea Syndrome (HGE / AHDS)**
- **Giardiasis / Parasitic Enteritis**
- **Dietary Indiscretion / Acute Gastritis**
- **Bacterial Enteritis (Salmonella / E. coli)**
- **Bovine Coccidiosis / Enteritis**
- **Enterotoxemia / Ruminal Acidosis**
- **Healthy / Normal Physiological Stool**

---

## 📁 Project Structure

```
Veterinary-Disease-Prediction/
│
├── run_app.bat                      # One-click Windows launcher
├── app.py                           # Main Streamlit web application
├── vision_analyzer.py               # Computer Vision stool analysis engine
├── disease_knowledge.py             # Veterinary clinical guides, triage & first-aid
├── train_model.py                   # Ensemble model training pipeline
├── test_system.py                   # Complete automated verification suite
├── requirements.txt                 # Project dependencies
├── models/
│   ├── vet_model.pkl                # Trained ensemble pipeline
│   └── model_metadata.json          # Model classes and accuracy metrics
├── dataset/
│   ├── veterinary_dataset.csv       # Clinical dataset (455 samples)
│   └── generate_dataset.py          # Synthetic dataset generator
└── sample_images/                   # Realistic sample images for 1-click testing
    ├── bloody_parvo_stool.jpg       # Canine Parvovirus bloody sample
    ├── melena_black_stool.jpg       # Upper GI bleed melena sample
    ├── normal_dog_stool.jpg         # Normal healthy dog stool
    ├── watery_diarrhea_stool.jpg    # Watery diarrhea sample
    └── yellow_giardia_stool.jpg     # Giardiasis mustard yellow sample
```
