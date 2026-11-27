import os
import json
import pandas as pd
import numpy as np
from PIL import Image
import streamlit as st

from vision_analyzer import StoolVisionAnalyzer
from disease_knowledge import DISEASE_KNOWLEDGE, SPECIES_VITAL_RANGES
from pure_model import VeterinaryEnsembleModel

# Page Configuration
st.set_page_config(
    page_title="VetScan AI - Veterinary Disease & Fecal Diagnostic System",
    page_icon="🐾",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.2rem;
        font-weight: 800;
        color: #0d5c75;
        margin-bottom: 0.2rem;
    }
    .sub-header {
        font-size: 1.05rem;
        color: #4b6584;
        margin-bottom: 1.5rem;
    }
    .card {
        background-color: #f8fafc;
        border: 1px solid #e2e8f0;
        border-radius: 12px;
        padding: 20px;
        margin-bottom: 15px;
    }
    .badge-emergency {
        background-color: #ffebee;
        color: #c62828;
        border: 1px solid #ffcdd2;
        padding: 6px 14px;
        border-radius: 20px;
        font-weight: 700;
        display: inline-block;
    }
    .badge-warning {
        background-color: #fff3e0;
        color: #e65100;
        border: 1px solid #ffe0b2;
        padding: 6px 14px;
        border-radius: 20px;
        font-weight: 700;
        display: inline-block;
    }
    .badge-normal {
        background-color: #e8f5e9;
        color: #2e7d32;
        border: 1px solid #c8e6c9;
        padding: 6px 14px;
        border-radius: 20px;
        font-weight: 700;
        display: inline-block;
    }
    .stButton>button {
        background: linear-gradient(135deg, #0d5c75 0%, #1995ad 100%);
        color: white;
        font-weight: 600;
        border-radius: 8px;
        border: none;
        padding: 0.6rem 1.5rem;
        font-size: 1.05rem;
    }
    .stButton>button:hover {
        background: linear-gradient(135deg, #083c4d 0%, #127487 100%);
        color: white;
    }
</style>
""", unsafe_allow_html=True)

# Helper function to load model
@st.cache_resource
def load_model():
    model_path = 'models/vet_model.json'
    if not os.path.exists(model_path):
        # Fallback path if run from root
        model_path = 'Veterinary-Disease-Prediction/models/vet_model.json'
    if os.path.exists(model_path):
        return VeterinaryEnsembleModel.load(model_path)
    return None

model = load_model()
vision_analyzer = StoolVisionAnalyzer()

# Sidebar: App Settings and Info
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/2809/2809772.png", width=70)
    st.markdown("### 🐾 **VetScan AI Diagnostic**")
    st.caption("AI-Powered Multimodal Veterinary Clinical Diagnosis")
    st.markdown("---")

    st.markdown("#### ⚙️ **Diagnostic Settings**")
    enable_gemini = st.checkbox("Enable Google Gemini Vision AI", value=False, help="Connect Google Gemini API for deep multimodal second opinion")
    gemini_key = ""
    if enable_gemini:
        gemini_key = st.text_input("Gemini API Key", type="password", value=os.environ.get("GEMINI_API_KEY", ""))
        if not gemini_key:
            st.info("Enter your Gemini API key to enable multimodal AI reasoning.")

    st.markdown("---")
    st.markdown("#### 🚨 **Emergency Vet Hotline**")
    st.info("If your pet has collapsed, has uncontrollable bloody vomiting, or is unresponsive, locate your nearest **24/7 Veterinary Emergency Hospital** immediately.")
    
    st.markdown("---")
    st.caption("v2.0 • Built for Veterinary Clinics, Farmers, and Pet Guardians")

# App Title & Tabs
st.markdown('<div class="main-header">🐾 VetScan AI: Multi-Modal Veterinary Disease Prediction</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Accurately detect gastrointestinal and systemic diseases by combining animal clinical details with fecal image vision analysis.</div>', unsafe_allow_html=True)

tabs = st.tabs([
    "🩺 Disease Diagnosis & Fecal Scan", 
    "🧪 1-Click Preset Samples", 
    "📚 Veterinary Disease Guide", 
    "📊 Model Performance"
])

# ==========================================
# TAB 1: MAIN DIAGNOSIS
# ==========================================
with tabs[0]:
    col_input, col_vision = st.columns([1.1, 1], gap="large")

    # Column 1: Animal Clinical Profile
    with col_input:
        st.markdown("### 📋 1. Animal Details & Symptoms")
        
        c1, c2 = st.columns(2)
        with c1:
            animal = st.selectbox(
                "Animal Species", 
                ["Dog", "Cat", "Cow", "Goat", "Horse", "Sheep"],
                help="Select the animal type"
            )
        with c2:
            age = st.number_input("Age (Years)", min_value=0.1, max_value=25.0, value=2.0, step=0.5)

        # Species-specific temperature indicator
        vitals = SPECIES_VITAL_RANGES.get(animal, {"min_temp": 100.0, "max_temp": 102.5})
        
        c3, c4 = st.columns([1.2, 1])
        with c3:
            temp = st.number_input(
                "Body Temperature (°F)", 
                min_value=95.0, 
                max_value=108.0, 
                value=101.5, 
                step=0.1,
                help=f"Normal for {animal}: {vitals['min_temp']}°F - {vitals['max_temp']}°F"
            )
        with c4:
            if temp < vitals['min_temp']:
                st.warning(f"❄️ Hypothermia ({temp}°F)")
            elif temp > vitals['max_temp']:
                st.error(f"🔥 Fever ({temp}°F)")
            else:
                st.success(f"✅ Normal Temp ({temp}°F)")

        st.markdown("#### Clinical Symptoms Checklist")
        s1, s2 = st.columns(2)
        with s1:
            vomiting = st.selectbox(
                "Vomiting Frequency", 
                options=[0, 1, 2],
                format_func=lambda x: {0: "0 - None", 1: "1 - Mild / Occasional", 2: "2 - Severe / Projectile"}[x]
            )
            appetite = st.selectbox(
                "Appetite Status", 
                options=[2, 1, 0],
                format_func=lambda x: {2: "Normal Eating", 1: "Reduced Appetite", 0: "Complete Anorexia (Refusing food)"}[x]
            )
            dehydration = st.selectbox(
                "Dehydration Signs", 
                options=[0, 1, 2],
                format_func=lambda x: {0: "0 - Normal (Hydrated)", 1: "1 - Mild skin tenting", 2: "2 - Severe (Dry gums / sunken eyes)"}[x]
            )
        with s2:
            diarrhea = st.selectbox(
                "Diarrhea History", 
                options=[0, 1, 2],
                format_func=lambda x: {0: "0 - Normal Stool", 1: "1 - Soft / Mild Diarrhea", 2: "2 - Severe / Frequent / Watery"}[x]
            )
            lethargy = st.selectbox(
                "Energy / Lethargy Level", 
                options=[0, 1, 2],
                format_func=lambda x: {0: "0 - Active & Alert", 1: "1 - Mildly Lethargic", 2: "2 - Severely Weak / Collapsed"}[x]
            )
            abdominal_pain = st.selectbox(
                "Abdominal Pain / Tenderness", 
                options=[0, 1, 2],
                format_func=lambda x: {0: "0 - None (Relaxed)", 1: "1 - Mild tenderness", 2: "2 - Severe pain (Whining / Guarding)"}[x]
            )

        vaccination = st.selectbox(
            "Vaccination Status", 
            options=[2, 1, 0],
            format_func=lambda x: {2: "Fully Vaccinated (Up to date)", 1: "Partially Vaccinated / Overdue", 0: "Unvaccinated / Unknown"}[x]
        )

    # Column 2: Poop / Fecal Image Upload & Computer Vision
    with col_vision:
        st.markdown("### 📷 2. Poop / Stool Image Analysis")
        
        img_source = st.radio("Choose Image Source:", ["Upload File", "Take Photo with Camera", "Select Test Preset"], horizontal=True)
        
        poop_image = None
        
        if img_source == "Upload File":
            uploaded_file = st.file_uploader("Upload photograph of feces / stool sample:", type=["jpg", "jpeg", "png"])
            if uploaded_file is not None:
                poop_image = Image.open(uploaded_file)
        elif img_source == "Take Photo with Camera":
            camera_file = st.camera_input("Capture live photo of stool sample:")
            if camera_file is not None:
                poop_image = Image.open(camera_file)
        else: # Select Test Preset
            preset_options = {
                "Canine Parvo Bloody Diarrhea (Red/Watery)": "sample_images/bloody_parvo_stool.jpg",
                "Melena Tarry Black Stool (Upper GI Bleed)": "sample_images/melena_black_stool.jpg",
                "Normal Healthy Dog Stool (Brown/Formed)": "sample_images/normal_dog_stool.jpg",
                "Watery Diarrhea Puddle (Bacterial/Enteritis)": "sample_images/watery_diarrhea_stool.jpg",
                "Giardia Soft Yellow Mucus Stool": "sample_images/yellow_giardia_stool.jpg"
            }
            chosen_preset = st.selectbox("Select a realistic test sample:", list(preset_options.keys()))
            preset_path = preset_options[chosen_preset]
            if not os.path.exists(preset_path):
                preset_path = os.path.join("Veterinary-Disease-Prediction", preset_path)
            if os.path.exists(preset_path):
                poop_image = Image.open(preset_path)

        # Vision processing if image is available
        vision_result = None
        if poop_image is not None:
            st.image(poop_image, caption="Uploaded Stool Photograph", use_container_width=True)
            
            with st.spinner("Analyzing fecal image colors, textures, and fluid consistency..."):
                vision_result = vision_analyzer.analyze_image(poop_image)
            
            st.markdown("#### 🔬 Computer Vision Findings:")
            
            # Score card
            fs = vision_result['fecal_score']
            if fs >= 6:
                badge_class = "badge-emergency"
            elif fs in [4, 5]:
                badge_class = "badge-warning"
            else:
                badge_class = "badge-normal"

            st.markdown(f"""
            <div style="background-color: #f1f5f9; padding: 12px; border-radius: 8px; border-left: 5px solid #0d5c75; margin-bottom: 10px;">
                <strong>Detected Fecal Score:</strong> <span class="{badge_class}">Purina Score {fs}/7</span><br>
                <strong>Color Profile:</strong> {vision_result['color_description']}<br>
                <strong>Consistency:</strong> {vision_result['consistency_description']}
            </div>
            """, unsafe_allow_html=True)

            for finding in vision_result['findings']:
                st.caption(f"• {finding}")
                
            with st.expander("🔍 View Raw Vision Metrics (RGB/HSV/Coverage)"):
                st.json(vision_result['metrics'])
        else:
            st.info("👆 Please upload an image, capture via camera, or select a test sample above to complete the multi-modal diagnosis.")

    st.markdown("---")
    
    # Prediction Action Button
    predict_clicked = st.button("🚀 Run Comprehensive Multimodal Diagnosis", use_container_width=True)

    if predict_clicked:
        if model is None:
            st.error("Error: Trained model `models/vet_model.pkl` could not be loaded. Please run `train_model.py` first.")
        else:
            # Determine stool color & consistency (from vision if available, else standard fallback)
            if vision_result is not None:
                detected_color = vision_result['stool_color']
                detected_consistency = vision_result['stool_consistency']
            else:
                detected_color = "Brown"
                detected_consistency = "Formed_Normal" if diarrhea == 0 else ("Soft_Mushy" if diarrhea == 1 else "Watery_Liquid")

            input_data = pd.DataFrame([{
                'Animal': animal,
                'Age': age,
                'Temperature': temp,
                'Vomiting': vomiting,
                'Diarrhea': diarrhea,
                'Appetite': appetite,
                'Lethargy': lethargy,
                'Dehydration': dehydration,
                'AbdominalPain': abdominal_pain,
                'Vaccination': vaccination,
                'StoolColor': detected_color,
                'StoolConsistency': detected_consistency
            }])

            # Run prediction
            predicted_disease = model.predict(input_data)[0]
            probabilities = model.predict_proba(input_data)[0]
            classes = model.classes_
            prob_dict = {cls: prob for cls, prob in zip(classes, probabilities)}
            confidence = prob_dict[predicted_disease] * 100.0

            disease_info = DISEASE_KNOWLEDGE.get(predicted_disease, DISEASE_KNOWLEDGE["Healthy / Normal"])

            st.markdown("## 📊 Diagnostic Evaluation & Medical Report")
            
            # Triage Header Banner
            st.markdown(f"""
            <div style="background-color: {disease_info['urgency_color']}15; border: 2px solid {disease_info['urgency_color']}; padding: 18px; border-radius: 12px; margin-bottom: 20px;">
                <div style="font-size: 1.4rem; font-weight: 800; color: {disease_info['urgency_color']};">
                    {disease_info['urgency_level']} — {predicted_disease}
                </div>
                <div style="font-size: 1.05rem; font-weight: 600; margin-top: 6px; color: #334155;">
                    Confidence Score: {confidence:.1f}% &nbsp;|&nbsp; Patient: {animal} (Age: {age} yrs, Temp: {temp}°F)
                </div>
                <div style="margin-top: 8px; font-size: 0.95rem; color: #475569;">
                    {disease_info['mortality_warning']}
                </div>
            </div>
            """, unsafe_allow_html=True)

            # Details Columns
            r1, r2 = st.columns([1.2, 1])
            with r1:
                st.markdown("### 🔬 Clinical Pathology & Overview")
                st.write(disease_info['description'])

                st.markdown("#### 🚨 Common Clinical Signs:")
                for sign in disease_info['key_symptoms']:
                    st.markdown(f"- {sign}")

                st.markdown("#### 🏥 Immediate First-Aid & Home Support:")
                st.markdown("**What YOU SHOULD DO:**")
                for do_step in disease_info['first_aid_dos']:
                    st.markdown(f"✅ {do_step}")

                st.markdown("**What YOU MUST NOT DO:**")
                for dont_step in disease_info['first_aid_donts']:
                    st.markdown(f"❌ {dont_step}")

            with r2:
                st.markdown("### 📈 Probabilities Across Diseases")
                # Sorted probability chart
                prob_df = pd.DataFrame({
                    "Condition": classes,
                    "Probability (%)": [round(p * 100, 1) for p in probabilities]
                }).sort_values(by="Probability (%)", ascending=True)

                st.bar_chart(prob_df.set_index("Condition"), color="#0d5c75")

                st.markdown("### 🩺 Expected Veterinary Workup")
                for test in disease_info['vet_clinical_workup']:
                    st.markdown(f"🔬 {test}")

                st.markdown("### 💊 Standard Treatment Protocols")
                for med in disease_info['standard_treatments']:
                    st.markdown(f"💉 {med}")

            # Optional Gemini Multimodal Consultation
            if enable_gemini and gemini_key and poop_image is not None:
                st.markdown("---")
                st.markdown("### 🤖 Google Gemini Vision Multimodal Consultation")
                with st.spinner("Connecting to Google Gemini API for deep multimodal veterinary reasoning..."):
                    try:
                        from google import genai
                        client = genai.Client(api_key=gemini_key)
                        prompt = f"""
                        You are an expert board-certified veterinary gastroenterologist.
                        Analyze this stool sample image alongside the following clinical parameters:
                        - Species: {animal}
                        - Age: {age} years
                        - Body Temperature: {temp} °F (Normal for {animal}: {vitals['min_temp']}-{vitals['max_temp']} °F)
                        - Clinical signs: Vomiting={vomiting}/2, Diarrhea={diarrhea}/2, Appetite={appetite}/2, Lethargy={lethargy}/2, Dehydration={dehydration}/2, Abdominal Pain={abdominal_pain}/2, Vaccination={vaccination}/2.
                        - Preliminary Computer Vision Findings: Color={detected_color}, Consistency={detected_consistency}, Fecal Score={vision_result['fecal_score']}/7.
                        
                        Provide:
                        1. Visual evaluation of the stool (consistency, bleeding, color, mucus, abnormalities).
                        2. Top 3 differential diagnoses with clinical rationale.
                        3. Urgency level and emergency stabilization recommendations.
                        4. Specific diagnostic tests to order at the clinic.
                        """
                        response = client.models.generate_content(
                            model="gemini-2.5-flash",
                            contents=[poop_image, prompt]
                        )
                        st.markdown(response.text)
                    except Exception as e:
                        st.error(f"Gemini API Error: {str(e)}")

            # Printable / Downloadable Medical Summary
            st.markdown("---")
            report_text = f"""=====================================================
VETSCAN AI: VETERINARY DIAGNOSTIC MEDICAL REPORT
=====================================================
Date/Time: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}
Animal Species: {animal}
Age: {age} years
Body Temperature: {temp} °F (Ref: {vitals['min_temp']} - {vitals['max_temp']} °F)

CLINICAL SYMPTOMS RECORDED:
- Vomiting: {vomiting}/2
- Diarrhea: {diarrhea}/2
- Appetite: {appetite}/2
- Lethargy: {lethargy}/2
- Dehydration: {dehydration}/2
- Abdominal Pain: {abdominal_pain}/2
- Vaccination: {vaccination}/2

FECAL IMAGE VISION ANALYSIS:
- Purina Fecal Score: {vision_result['fecal_score'] if vision_result else 'N/A'}/7
- Stool Color: {detected_color}
- Consistency: {detected_consistency}

DIAGNOSTIC OUTCOME:
- Primary Predicted Disease: {predicted_disease}
- Model Confidence: {confidence:.2f}%
- Triage Urgency Level: {disease_info['urgency_level']}

FIRST-AID DO's:
{chr(10).join(['* ' + d for d in disease_info['first_aid_dos']])}

FIRST-AID DONT's:
{chr(10).join(['* ' + d for d in disease_info['first_aid_donts']])}

VETERINARY CLINICAL WORKUP:
{chr(10).join(['* ' + t for t in disease_info['vet_clinical_workup']])}

STANDARD TREATMENTS:
{chr(10).join(['* ' + t for t in disease_info['standard_treatments']])}

DISCLAIMER:
This report is generated by an automated multi-modal artificial intelligence system
for screening and triage purposes. It is not a replacement for in-person evaluation
by a licensed Veterinary Medical Doctor.
=====================================================
"""
            st.download_button(
                label="📥 Download Clinical Diagnostic Report (.txt)",
                data=report_text,
                file_name=f"vetscan_report_{animal.lower()}_{predicted_disease.replace(' ', '_').lower()}.txt",
                mime="text/plain"
            )

# ==========================================
# TAB 2: INTERACTIVE PRESET SAMPLES TESTER
# ==========================================
with tabs[1]:
    st.markdown("### 🧪 Test Built-in Real-World Sample Images")
    st.write("Click any sample image below to inspect its visual features and test the automated diagnostic engine.")

    samples = [
        {"title": "🚨 Canine Parvovirus (Bloody Stool)", "file": "sample_images/bloody_parvo_stool.jpg", "animal": "Dog", "age": 0.8, "temp": 104.5, "desc": "6-month-old unvaccinated puppy with bloody watery diarrhea, vomiting, and high fever."},
        {"title": "⚠️ Upper GI Bleed / Melena (Tarry Black)", "file": "sample_images/melena_black_stool.jpg", "animal": "Dog", "age": 5.0, "temp": 101.5, "desc": "Adult dog with black tarry stool indicating digested blood from gastric ulceration."},
        {"title": "🟢 Healthy Normal Stool (Brown/Formed)", "file": "sample_images/normal_dog_stool.jpg", "animal": "Dog", "age": 3.0, "temp": 101.8, "desc": "Healthy vaccinated dog with firm, well-formed brown stool and normal vitals."},
        {"title": "⚠️ Watery Diarrhea (Bacterial Enteritis)", "file": "sample_images/watery_diarrhea_stool.jpg", "animal": "Dog", "age": 2.0, "temp": 103.8, "desc": "Acute bacterial gastroenteritis (Salmonella/E. coli) with watery unformed diarrhea puddle."},
        {"title": "🟡 Giardiasis (Mustard Yellow / Mucus)", "file": "sample_images/yellow_giardia_stool.jpg", "animal": "Dog", "age": 1.5, "temp": 101.9, "desc": "Protozoal Giardia infection showing unformed greasy mustard-yellow stool with mucus sheen."}
    ]

    cols = st.columns(len(samples))
    for idx, s in enumerate(samples):
        with cols[idx]:
            p_path = s["file"]
            if not os.path.exists(p_path):
                p_path = os.path.join("Veterinary-Disease-Prediction", p_path)
            if os.path.exists(p_path):
                im = Image.open(p_path)
                st.image(im, caption=s["title"], use_container_width=True)
                st.caption(s["desc"])
                if st.button(f"Analyze Sample {idx+1}", key=f"sample_btn_{idx}"):
                    v_res = vision_analyzer.analyze_image(im)
                    st.success(f"**Color:** {v_res['color_description']}")
                    st.info(f"**Consistency:** {v_res['consistency_description']}")

# ==========================================
# TAB 3: VETERINARY DISEASE ENCYCLOPEDIA
# ==========================================
with tabs[2]:
    st.markdown("### 📚 Veterinary Gastrointestinal Disease Encyclopedia")
    st.write("Browse comprehensive veterinary guides for conditions detectable by VetScan AI.")

    for d_name, d_data in DISEASE_KNOWLEDGE.items():
        with st.expander(f"{d_data['urgency_level']} — {d_name}"):
            st.markdown(f"**Pathology & Overview:** {d_data['description']}")
            st.markdown(f"**Urgency & Mortality:** {d_data['mortality_warning']}")
            
            c_a, c_b = st.columns(2)
            with c_a:
                st.markdown("**Typical Clinical Signs:**")
                for k in d_data['key_symptoms']:
                    st.markdown(f"- {k}")
                st.markdown("**First-Aid Action Items (Do's):**")
                for d in d_data['first_aid_dos']:
                    st.markdown(f"✅ {d}")
            with c_b:
                st.markdown("**First-Aid Warnings (Don'ts):**")
                for d in d_data['first_aid_donts']:
                    st.markdown(f"❌ {d}")
                st.markdown("**Veterinary Clinical Diagnostics:**")
                for w in d_data['vet_clinical_workup']:
                    st.markdown(f"🔬 {w}")
                st.markdown("**Standard Treatment Protocols:**")
                for t in d_data['standard_treatments']:
                    st.markdown(f"💊 {t}")

# ==========================================
# TAB 4: MODEL PERFORMANCE & METRICS
# ==========================================
with tabs[3]:
    st.markdown("### 📊 Machine Learning Model Architecture & Performance")
    
    meta_path = 'models/model_metadata.json'
    if not os.path.exists(meta_path):
        meta_path = 'Veterinary-Disease-Prediction/models/model_metadata.json'
        
    if os.path.exists(meta_path):
        with open(meta_path, 'r') as f:
            metadata = json.load(f)
            
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Validation Accuracy", f"{metadata['accuracy']}%")
        m2.metric("Diseases Classified", len(metadata['classes']))
        m3.metric("Species Supported", len(metadata['animals_supported']))
        m4.metric("Dataset Samples", metadata['total_samples'])
        
        st.markdown("#### Classifier Architecture:")
        st.markdown("""
        - **Model Type:** Soft Voting Ensemble (`RandomForestClassifier` + `GradientBoostingClassifier`)
        - **Feature Preprocessing:** Categorical features encoded with `OneHotEncoder`, numeric features normalized with `StandardScaler`
        - **Multimodal Fusion:** Stool computer vision extraction (HSV Hue color analysis, Purina Fecal Consistency scoring, sheen detection) fused with clinical tabular features
        """)
        
        st.markdown("#### Supported Disease Classes:")
        st.write(", ".join(metadata['classes']))
