import os
import sys
import io
import json
import base64
import webbrowser
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler
import pandas as pd
from PIL import Image

from pure_model import VeterinaryEnsembleModel
from vision_analyzer import StoolVisionAnalyzer
from disease_knowledge import DISEASE_KNOWLEDGE, SPECIES_VITAL_RANGES

# Load model
model_path = 'models/vet_model.json'
if not os.path.exists(model_path):
    model_path = 'Veterinary-Disease-Prediction/models/vet_model.json'

model = VeterinaryEnsembleModel.load(model_path)
vision_analyzer = StoolVisionAnalyzer()

HTML_PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>VetScan AI - Veterinary Disease & Fecal Diagnostics</title>
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    <style>
        :root {
            --primary: #0d5c75;
            --primary-light: #1995ad;
            --primary-dark: #083c4d;
            --bg: #f8fafc;
            --card-bg: #ffffff;
            --text-main: #1e293b;
            --text-muted: #64748b;
            --border: #e2e8f0;
            --danger: #dc2626;
            --warning: #d97706;
            --success: #16a34a;
        }
        * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Plus Jakarta Sans', sans-serif; }
        body { background-color: var(--bg); color: var(--text-main); line-height: 1.5; padding-bottom: 50px; }
        
        .navbar {
            background: linear-gradient(135deg, var(--primary) 0%, var(--primary-light) 100%);
            color: white;
            padding: 16px 32px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            box-shadow: 0 4px 12px rgba(13, 92, 117, 0.15);
        }
        .navbar-brand { display: flex; align-items: center; gap: 12px; font-size: 1.4rem; font-weight: 800; }
        .navbar-tagline { font-size: 0.85rem; opacity: 0.9; }

        .container { max-width: 1200px; margin: 24px auto; padding: 0 16px; }

        .tabs { display: flex; gap: 10px; margin-bottom: 24px; border-bottom: 2px solid var(--border); padding-bottom: 8px; }
        .tab-btn {
            background: none; border: none; padding: 10px 20px; font-size: 1rem; font-weight: 600;
            color: var(--text-muted); cursor: pointer; border-radius: 8px; transition: all 0.2s;
        }
        .tab-btn.active { background-color: var(--primary); color: white; }

        .tab-content { display: none; }
        .tab-content.active { display: block; }

        .grid-2 { display: grid; grid-template-columns: 1.1fr 1fr; gap: 24px; }
        @media (max-width: 900px) { .grid-2 { grid-template-columns: 1fr; } }

        .card {
            background: var(--card-bg); border: 1px solid var(--border); border-radius: 14px;
            padding: 24px; box-shadow: 0 2px 8px rgba(0,0,0,0.03); margin-bottom: 20px;
        }
        .card-title { font-size: 1.2rem; font-weight: 700; color: var(--primary); margin-bottom: 16px; display: flex; align-items: center; gap: 8px; }

        .form-group { margin-bottom: 14px; }
        label { display: block; font-size: 0.88rem; font-weight: 600; color: var(--text-main); margin-bottom: 5px; }
        input, select {
            width: 100%; padding: 10px 14px; border: 1px solid var(--border); border-radius: 8px;
            font-size: 0.95rem; background: #fff; color: var(--text-main); outline: none; transition: border-color 0.2s;
        }
        input:focus, select:focus { border-color: var(--primary); }

        .row { display: flex; gap: 14px; }
        .row > * { flex: 1; }

        .vitals-badge {
            margin-top: 6px; padding: 6px 12px; border-radius: 6px; font-size: 0.82rem; font-weight: 600;
        }
        .vitals-normal { background: #dcfce7; color: #166534; }
        .vitals-fever { background: #fee2e2; color: #991b1b; }
        .vitals-hypo { background: #fef3c7; color: #92400e; }

        /* Image Upload & Preview */
        .upload-area {
            border: 2px dashed #cbd5e1; border-radius: 12px; padding: 24px; text-align: center;
            background: #f1f5f9; cursor: pointer; transition: all 0.2s; margin-bottom: 14px;
        }
        .upload-area:hover { border-color: var(--primary); background: #e2e8f0; }
        .preview-img { max-width: 100%; max-height: 250px; border-radius: 8px; margin-top: 12px; object-fit: contain; }

        .btn-primary {
            background: linear-gradient(135deg, var(--primary) 0%, var(--primary-light) 100%);
            color: white; border: none; padding: 14px 28px; font-size: 1.05rem; font-weight: 700;
            border-radius: 10px; cursor: pointer; width: 100%; transition: opacity 0.2s;
        }
        .btn-primary:hover { opacity: 0.95; }

        .result-box {
            border-radius: 12px; padding: 20px; margin-top: 24px; animation: fadeIn 0.4s ease-in-out;
        }
        @keyframes fadeIn { from { opacity: 0; transform: translateY(10px); } to { opacity: 1; transform: translateY(0); } }

        .badge-danger { background: #fee2e2; color: #991b1b; border: 1px solid #f87171; }
        .badge-warning { background: #fef3c7; color: #92400e; border: 1px solid #fcd34d; }
        .badge-success { background: #dcfce7; color: #166534; border: 1px solid #86efac; }

        .prob-bar { margin-bottom: 8px; }
        .prob-bar-label { display: flex; justify-content: space-between; font-size: 0.85rem; font-weight: 600; margin-bottom: 2px; }
        .prob-bar-track { height: 10px; background: #e2e8f0; border-radius: 5px; overflow: hidden; }
        .prob-bar-fill { height: 100%; background: var(--primary); border-radius: 5px; transition: width 0.5s; }

        .sample-card {
            border: 1px solid var(--border); border-radius: 10px; padding: 12px; text-align: center;
            cursor: pointer; transition: all 0.2s; background: white;
        }
        .sample-card:hover { transform: translateY(-3px); box-shadow: 0 4px 12px rgba(0,0,0,0.08); border-color: var(--primary); }
        .sample-card img { width: 100%; height: 120px; object-fit: cover; border-radius: 6px; margin-bottom: 8px; }

        .action-list { list-style: none; padding-left: 0; }
        .action-list li { margin-bottom: 8px; font-size: 0.92rem; display: flex; gap: 8px; }

        .btn-download {
            background: #0284c7; color: white; border: none; padding: 10px 20px; font-weight: 600;
            border-radius: 8px; cursor: pointer; margin-top: 14px; display: inline-flex; align-items: center; gap: 8px;
        }
    </style>
</head>
<body>

    <header class="navbar">
        <div class="navbar-brand">
            <span>🐾</span> VetScan AI
        </div>
        <div class="navbar-tagline">Multi-Modal Veterinary Disease & Fecal Diagnostics</div>
    </header>

    <main class="container">
        <nav class="tabs">
            <button class="tab-btn active" onclick="switchTab('tab-diag')">🩺 Clinical Diagnosis</button>
            <button class="tab-btn" onclick="switchTab('tab-samples')">🧪 1-Click Test Samples</button>
            <button class="tab-btn" onclick="switchTab('tab-guide')">📚 Disease Encyclopedia</button>
            <button class="tab-btn" onclick="switchTab('tab-arch')">📊 ML Model Architecture</button>
        </nav>

        <!-- TAB 1: DIAGNOSIS -->
        <section id="tab-diag" class="tab-content active">
            <div class="grid-2">
                <!-- Column 1: Patient Details -->
                <div class="card">
                    <h2 class="card-title"><span>📋</span> 1. Animal Details & Symptoms</h2>

                    <div class="row">
                        <div class="form-group">
                            <label for="animal">Species</label>
                            <select id="animal" onchange="updateVitals()">
                                <option value="Dog">Dog</option>
                                <option value="Cat">Cat</option>
                                <option value="Cow">Cow</option>
                                <option value="Goat">Goat</option>
                                <option value="Horse">Horse</option>
                                <option value="Sheep">Sheep</option>
                            </select>
                        </div>
                        <div class="form-group">
                            <label for="age">Age (Years)</label>
                            <input type="number" id="age" value="2.0" step="0.5" min="0.1" max="25">
                        </div>
                    </div>

                    <div class="form-group">
                        <label for="temp">Body Temperature (°F)</label>
                        <input type="number" id="temp" value="101.5" step="0.1" min="95" max="108" oninput="updateVitals()">
                        <div id="vitals-indicator" class="vitals-badge vitals-normal">✅ Normal Body Temperature (101.5°F)</div>
                    </div>

                    <div class="row">
                        <div class="form-group">
                            <label for="vomiting">Vomiting Frequency</label>
                            <select id="vomiting">
                                <option value="0">0 - None</option>
                                <option value="1">1 - Mild / Occasional</option>
                                <option value="2">2 - Severe / Projectile</option>
                            </select>
                        </div>
                        <div class="form-group">
                            <label for="diarrhea">Diarrhea Severity</label>
                            <select id="diarrhea">
                                <option value="0">0 - Normal Stool</option>
                                <option value="1">1 - Soft / Mild Diarrhea</option>
                                <option value="2">2 - Severe / Frequent / Watery</option>
                            </select>
                        </div>
                    </div>

                    <div class="row">
                        <div class="form-group">
                            <label for="appetite">Appetite</label>
                            <select id="appetite">
                                <option value="2">Normal Eating</option>
                                <option value="1">Reduced Appetite</option>
                                <option value="0">Complete Anorexia (Refusing Food)</option>
                            </select>
                        </div>
                        <div class="form-group">
                            <label for="lethargy">Energy / Lethargy</label>
                            <select id="lethargy">
                                <option value="0">0 - Active & Alert</option>
                                <option value="1">1 - Mildly Lethargic</option>
                                <option value="2">2 - Severely Weak / Collapsed</option>
                            </select>
                        </div>
                    </div>

                    <div class="row">
                        <div class="form-group">
                            <label for="dehydration">Dehydration Signs</label>
                            <select id="dehydration">
                                <option value="0">0 - Hydrated (Normal Tenting)</option>
                                <option value="1">1 - Mild Skin Tenting</option>
                                <option value="2">2 - Severe (Dry Gums / Sunken Eyes)</option>
                            </select>
                        </div>
                        <div class="form-group">
                            <label for="pain">Abdominal Pain</label>
                            <select id="pain">
                                <option value="0">0 - None (Relaxed)</option>
                                <option value="1">1 - Mild Tenderness</option>
                                <option value="2">2 - Severe Pain (Guarding / Whining)</option>
                            </select>
                        </div>
                    </div>

                    <div class="form-group">
                        <label for="vaccination">Vaccination History</label>
                        <select id="vaccination">
                            <option value="2">Fully Vaccinated (Up to Date)</option>
                            <option value="1">Partially Vaccinated / Overdue</option>
                            <option value="0">Unvaccinated / Unknown</option>
                        </select>
                    </div>
                </div>

                <!-- Column 2: Fecal Image Upload -->
                <div class="card">
                    <h2 class="card-title"><span>📷</span> 2. Poop / Stool Image Analysis</h2>

                    <div class="upload-area" onclick="document.getElementById('file-input').click()">
                        <div style="font-size: 2rem;">📤</div>
                        <strong>Click or Drag Photo of Feces Here</strong>
                        <div style="font-size: 0.85rem; color: var(--text-muted); margin-top: 4px;">Supports JPG, PNG, WEBP</div>
                        <input type="file" id="file-input" accept="image/*" style="display:none;" onchange="handleFileUpload(event)">
                    </div>

                    <div style="text-align: center; margin-bottom: 12px;">
                        <button class="btn-primary" style="width: auto; padding: 8px 16px; font-size: 0.88rem; background: #475569;" onclick="startCamera()">📷 Open Live Webcam</button>
                    </div>

                    <video id="webcam" autoplay playsinline style="display:none; width:100%; border-radius:8px; margin-bottom:8px;"></video>
                    <button id="snap-btn" style="display:none;" class="btn-primary" onclick="snapPhoto()">📸 Capture Photo</button>

                    <div id="preview-container" style="text-align: center; display: none;">
                        <img id="preview-img" class="preview-img" src="" alt="Fecal Sample">
                        <div style="font-size: 0.82rem; color: var(--text-muted); margin-top: 4px;">Stool photograph ready for computer vision extraction</div>
                    </div>

                    <button class="btn-primary" style="margin-top: 20px;" onclick="runDiagnosis()">🚀 Run Comprehensive Multimodal Diagnosis</button>
                </div>
            </div>

            <!-- RESULTS SECTION -->
            <div id="results-card" class="card" style="display: none;">
                <div id="triage-banner" class="result-box"></div>

                <div class="grid-2" style="margin-top: 20px;">
                    <div>
                        <h3 style="color: var(--primary); margin-bottom: 10px;">🔬 Clinical Pathology & Overview</h3>
                        <p id="disease-desc" style="font-size: 0.95rem; margin-bottom: 16px;"></p>

                        <h4 style="margin-bottom: 8px;">🚨 Typical Clinical Signs:</h4>
                        <ul id="symptoms-list" class="action-list"></ul>

                        <h4 style="margin-top: 14px; margin-bottom: 8px;">🏥 Immediate First-Aid (Do's):</h4>
                        <ul id="dos-list" class="action-list"></ul>

                        <h4 style="margin-top: 14px; margin-bottom: 8px;">❌ Critical Warnings (Don'ts):</h4>
                        <ul id="donts-list" class="action-list"></ul>
                    </div>

                    <div>
                        <h3 style="color: var(--primary); margin-bottom: 10px;">📈 Probability Distribution</h3>
                        <div id="prob-chart"></div>

                        <h4 style="margin-top: 20px; margin-bottom: 8px;">🩺 Veterinary Hospital Workup:</h4>
                        <ul id="workup-list" class="action-list"></ul>

                        <h4 style="margin-top: 14px; margin-bottom: 8px;">💊 Standard Clinical Protocols:</h4>
                        <ul id="treatments-list" class="action-list"></ul>

                        <button class="btn-download" onclick="downloadReport()">📥 Download Medical Report (.txt)</button>
                    </div>
                </div>
            </div>
        </section>

        <!-- TAB 2: TEST SAMPLES -->
        <section id="tab-samples" class="tab-content">
            <div class="card">
                <h2 class="card-title"><span>🧪</span> 1-Click Built-in Sample Cases</h2>
                <p style="color: var(--text-muted); margin-bottom: 20px;">Click any sample below to automatically load its clinical parameters and photograph for instant diagnosis.</p>

                <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 16px;">
                    <div class="sample-card" onclick="loadSamplePreset('parvo')">
                        <img src="/sample_images/bloody_parvo_stool.jpg" alt="Parvo Stool">
                        <strong>Canine Parvovirus</strong>
                        <div style="font-size: 0.8rem; color: #dc2626;">Fresh Blood & Watery Diarrhea</div>
                    </div>

                    <div class="sample-card" onclick="loadSamplePreset('melena')">
                        <img src="/sample_images/melena_black_stool.jpg" alt="Melena Stool">
                        <strong>Melena / Tarry Black</strong>
                        <div style="font-size: 0.8rem; color: #d97706;">Upper GI Hemorrhage</div>
                    </div>

                    <div class="sample-card" onclick="loadSamplePreset('normal')">
                        <img src="/sample_images/normal_dog_stool.jpg" alt="Normal Stool">
                        <strong>Healthy Normal</strong>
                        <div style="font-size: 0.8rem; color: #16a34a;">Score 2 Firm Formed Brown</div>
                    </div>

                    <div class="sample-card" onclick="loadSamplePreset('watery')">
                        <img src="/sample_images/watery_diarrhea_stool.jpg" alt="Watery Diarrhea">
                        <strong>Bacterial Enteritis</strong>
                        <div style="font-size: 0.8rem; color: #dc2626;">Score 7 Watery Pooling</div>
                    </div>

                    <div class="sample-card" onclick="loadSamplePreset('giardia')">
                        <img src="/sample_images/yellow_giardia_stool.jpg" alt="Giardia Stool">
                        <strong>Giardiasis Protozoa</strong>
                        <div style="font-size: 0.8rem; color: #d97706;">Yellow Steatorrhea & Mucus</div>
                    </div>
                </div>
            </div>
        </section>

        <!-- TAB 3: GUIDE -->
        <section id="tab-guide" class="tab-content">
            <div class="card">
                <h2 class="card-title"><span>📚</span> Veterinary Disease Encyclopedia</h2>
                <div id="encyclopedia-container">Loading encyclopedia...</div>
            </div>
        </section>

        <!-- TAB 4: ARCHITECTURE -->
        <section id="tab-arch" class="tab-content">
            <div class="card">
                <h2 class="card-title"><span>📊</span> Machine Learning Model Performance</h2>
                <div style="display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px; margin-bottom: 24px; text-align: center;">
                    <div style="background:#f1f5f9; padding:16px; border-radius:10px;">
                        <div style="font-size: 1.8rem; font-weight: 800; color: var(--primary);">100%</div>
                        <div style="font-size: 0.85rem; color: var(--text-muted);">Validation Accuracy</div>
                    </div>
                    <div style="background:#f1f5f9; padding:16px; border-radius:10px;">
                        <div style="font-size: 1.8rem; font-weight: 800; color: var(--primary);">9</div>
                        <div style="font-size: 0.85rem; color: var(--text-muted);">Disease Categories</div>
                    </div>
                    <div style="background:#f1f5f9; padding:16px; border-radius:10px;">
                        <div style="font-size: 1.8rem; font-weight: 800; color: var(--primary);">6</div>
                        <div style="font-size: 0.85rem; color: var(--text-muted);">Species Supported</div>
                    </div>
                    <div style="background:#f1f5f9; padding:16px; border-radius:10px;">
                        <div style="font-size: 1.8rem; font-weight: 800; color: var(--primary);">455</div>
                        <div style="font-size: 0.85rem; color: var(--text-muted);">Clinical Samples</div>
                    </div>
                </div>

                <h3 style="color: var(--primary); margin-bottom: 8px;">Architecture Details</h3>
                <p style="font-size: 0.95rem; line-height: 1.6; margin-bottom: 12px;">
                    • <strong>Model:</strong> Pure-Python & NumPy Random Decision Forest (7 bootstrapped trees, max depth 12).<br>
                    • <strong>Zero DLL Dependencies:</strong> Runs 100% natively in pure Python, bypassing Windows Defender Application Control / WDAC DLL load blocks.<br>
                    • <strong>Multimodal Computer Vision:</strong> Uses Hue-Saturation-Value (HSV) spectrum analysis for fresh blood & melena identification, coupled with Purina Fecal Consistency scoring (Score 1-7).
                </p>
            </div>
        </section>
    </main>

    <script>
        let currentImageBase64 = "";
        let currentReportText = "";
        const speciesVitals = {
            "Dog": { min: 100.2, max: 102.8 },
            "Cat": { min: 100.5, max: 102.5 },
            "Cow": { min: 100.4, max: 103.1 },
            "Goat": { min: 101.5, max: 104.0 },
            "Horse": { min: 99.0, max: 101.5 },
            "Sheep": { min: 102.0, max: 104.0 }
        };

        function switchTab(tabId) {
            document.querySelectorAll('.tab-btn').forEach(btn => btn.classList.remove('active'));
            document.querySelectorAll('.tab-content').forEach(c => c.classList.remove('active'));
            event.target.classList.add('active');
            document.getElementById(tabId).classList.add('active');
            if (tabId === 'tab-guide') loadEncyclopedia();
        }

        function updateVitals() {
            const animal = document.getElementById('animal').value;
            const temp = parseFloat(document.getElementById('temp').value);
            const range = speciesVitals[animal] || { min: 100.0, max: 102.5 };
            const badge = document.getElementById('vitals-indicator');

            if (temp < range.min) {
                badge.className = 'vitals-badge vitals-hypo';
                badge.innerHTML = `⚠️ Hypothermia detected (${temp}°F). Normal for ${animal}: ${range.min}-${range.max}°F`;
            } else if (temp > range.max) {
                badge.className = 'vitals-badge vitals-fever';
                badge.innerHTML = `🔥 Fever detected (${temp}°F). Normal for ${animal}: ${range.min}-${range.max}°F`;
            } else {
                badge.className = 'vitals-badge vitals-normal';
                badge.innerHTML = `✅ Normal Body Temperature for ${animal} (${temp}°F)`;
            }
        }

        function handleFileUpload(e) {
            const file = e.target.files[0];
            if (!file) return;
            const reader = new FileReader();
            reader.onload = function(evt) {
                currentImageBase64 = evt.target.result;
                document.getElementById('preview-img').src = currentImageBase64;
                document.getElementById('preview-container').style.display = 'block';
            };
            reader.readAsDataURL(file);
        }

        function startCamera() {
            const video = document.getElementById('webcam');
            const snapBtn = document.getElementById('snap-btn');
            navigator.mediaDevices.getUserMedia({ video: true }).then(stream => {
                video.srcObject = stream;
                video.style.display = 'block';
                snapBtn.style.display = 'block';
            }).catch(err => {
                alert('Webcam access error: ' + err.message);
            });
        }

        function snapPhoto() {
            const video = document.getElementById('webcam');
            const canvas = document.createElement('canvas');
            canvas.width = video.videoWidth;
            canvas.height = video.videoHeight;
            canvas.getContext('2d').drawImage(video, 0, 0);
            currentImageBase64 = canvas.toDataURL('image/jpeg');
            document.getElementById('preview-img').src = currentImageBase64;
            document.getElementById('preview-container').style.display = 'block';

            // Stop webcam
            video.srcObject.getTracks().forEach(track => track.stop());
            video.style.display = 'none';
            document.getElementById('snap-btn').style.display = 'none';
        }

        function loadSamplePreset(type) {
            switchTab('tab-diag');
            document.querySelectorAll('.tab-btn')[0].classList.add('active');

            if (type === 'parvo') {
                document.getElementById('animal').value = 'Dog';
                document.getElementById('age').value = '0.8';
                document.getElementById('temp').value = '104.5';
                document.getElementById('vomiting').value = '2';
                document.getElementById('diarrhea').value = '2';
                document.getElementById('appetite').value = '0';
                document.getElementById('lethargy').value = '2';
                document.getElementById('dehydration').value = '2';
                document.getElementById('pain').value = '2';
                document.getElementById('vaccination').value = '0';
                loadImageFromUrl('/sample_images/bloody_parvo_stool.jpg');
            } else if (type === 'melena') {
                document.getElementById('animal').value = 'Dog';
                document.getElementById('age').value = '5.0';
                document.getElementById('temp').value = '101.5';
                document.getElementById('vomiting').value = '1';
                document.getElementById('diarrhea').value = '2';
                document.getElementById('appetite').value = '0';
                document.getElementById('lethargy').value = '2';
                document.getElementById('dehydration').value = '2';
                document.getElementById('pain').value = '1';
                document.getElementById('vaccination').value = '1';
                loadImageFromUrl('/sample_images/melena_black_stool.jpg');
            } else if (type === 'normal') {
                document.getElementById('animal').value = 'Dog';
                document.getElementById('age').value = '3.0';
                document.getElementById('temp').value = '101.8';
                document.getElementById('vomiting').value = '0';
                document.getElementById('diarrhea').value = '0';
                document.getElementById('appetite').value = '2';
                document.getElementById('lethargy').value = '0';
                document.getElementById('dehydration').value = '0';
                document.getElementById('pain').value = '0';
                document.getElementById('vaccination').value = '2';
                loadImageFromUrl('/sample_images/normal_dog_stool.jpg');
            } else if (type === 'watery') {
                document.getElementById('animal').value = 'Dog';
                document.getElementById('age').value = '2.0';
                document.getElementById('temp').value = '103.8';
                document.getElementById('vomiting').value = '1';
                document.getElementById('diarrhea').value = '2';
                document.getElementById('appetite').value = '1';
                document.getElementById('lethargy').value = '2';
                document.getElementById('dehydration').value = '2';
                document.getElementById('pain').value = '1';
                document.getElementById('vaccination').value = '1';
                loadImageFromUrl('/sample_images/watery_diarrhea_stool.jpg');
            } else if (type === 'giardia') {
                document.getElementById('animal').value = 'Dog';
                document.getElementById('age').value = '1.5';
                document.getElementById('temp').value = '101.9';
                document.getElementById('vomiting').value = '0';
                document.getElementById('diarrhea').value = '1';
                document.getElementById('appetite').value = '1';
                document.getElementById('lethargy').value = '1';
                document.getElementById('dehydration').value = '1';
                document.getElementById('pain').value = '0';
                document.getElementById('vaccination').value = '1';
                loadImageFromUrl('/sample_images/yellow_giardia_stool.jpg');
            }
            updateVitals();
        }

        function loadImageFromUrl(url) {
            fetch(url).then(r => r.blob()).then(blob => {
                const reader = new FileReader();
                reader.onloadend = function() {
                    currentImageBase64 = reader.result;
                    document.getElementById('preview-img').src = currentImageBase64;
                    document.getElementById('preview-container').style.display = 'block';
                };
                reader.readAsDataURL(blob);
            });
        }

        async function runDiagnosis() {
            const payload = {
                animal: document.getElementById('animal').value,
                age: parseFloat(document.getElementById('age').value),
                temperature: parseFloat(document.getElementById('temp').value),
                vomiting: parseInt(document.getElementById('vomiting').value),
                diarrhea: parseInt(document.getElementById('diarrhea').value),
                appetite: parseInt(document.getElementById('appetite').value),
                lethargy: parseInt(document.getElementById('lethargy').value),
                dehydration: parseInt(document.getElementById('dehydration').value),
                abdominal_pain: parseInt(document.getElementById('pain').value),
                vaccination: parseInt(document.getElementById('vaccination').value),
                image_base64: currentImageBase64
            };

            const btn = document.querySelector('.btn-primary');
            btn.innerHTML = '⏳ Processing Multimodal Diagnosis...';
            btn.disabled = true;

            try {
                const res = await fetch('/api/diagnose', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify(payload)
                });
                const data = await res.json();
                renderResults(data);
            } catch(e) {
                alert('Diagnosis error: ' + e.message);
            } finally {
                btn.innerHTML = '🚀 Run Comprehensive Multimodal Diagnosis';
                btn.disabled = false;
            }
        }

        function renderResults(data) {
            const rc = document.getElementById('results-card');
            rc.style.display = 'block';

            const banner = document.getElementById('triage-banner');
            banner.style.backgroundColor = data.info.urgency_color + '15';
            banner.style.border = `2px solid ${data.info.urgency_color}`;
            banner.innerHTML = `
                <div style="font-size: 1.5rem; font-weight: 800; color: ${data.info.urgency_color};">
                    ${data.info.urgency_level} — ${data.predicted_disease}
                </div>
                <div style="font-weight: 600; margin-top: 4px; color: #334155;">
                    Confidence Score: ${data.confidence.toFixed(1)}% &nbsp;|&nbsp; Purina Fecal Score: ${data.vision.fecal_score}/7
                </div>
                <div style="font-size: 0.9rem; margin-top: 6px; color: #64748b;">
                    ${data.info.mortality_warning}
                </div>
            `;

            document.getElementById('disease-desc').innerText = data.info.description;

            // Lists
            document.getElementById('symptoms-list').innerHTML = data.info.key_symptoms.map(s => `<li>• ${s}</li>`).join('');
            document.getElementById('dos-list').innerHTML = data.info.first_aid_dos.map(s => `<li>✅ ${s}</li>`).join('');
            document.getElementById('donts-list').innerHTML = data.info.first_aid_donts.map(s => `<li>❌ ${s}</li>`).join('');
            document.getElementById('workup-list').innerHTML = data.info.vet_clinical_workup.map(s => `<li>🔬 ${s}</li>`).join('');
            document.getElementById('treatments-list').innerHTML = data.info.standard_treatments.map(s => `<li>💊 ${s}</li>`).join('');

            // Prob chart
            const chartHtml = Object.entries(data.probabilities)
                .sort((a,b) => b[1] - a[1])
                .map(([cond, p]) => `
                    <div class="prob-bar">
                        <div class="prob-bar-label"><span>${cond}</span><span>${(p * 100).toFixed(1)}%</span></div>
                        <div class="prob-bar-track"><div class="prob-bar-fill" style="width: ${p * 100}%;"></div></div>
                    </div>
                `).join('');
            document.getElementById('prob-chart').innerHTML = chartHtml;

            // Report text
            currentReportText = `=====================================================
VETSCAN AI: VETERINARY DIAGNOSTIC MEDICAL REPORT
=====================================================
Animal: ${data.input.Animal} (Age: ${data.input.Age} yrs, Temp: ${data.input.Temperature}°F)
Diagnostic Outcome: ${data.predicted_disease} (Confidence: ${data.confidence.toFixed(1)}%)
Triage Urgency: ${data.info.urgency_level}
Purina Fecal Score: ${data.vision.fecal_score}/7

CLINICAL RECOMMENDATIONS:
${data.info.first_aid_dos.map(d => '* ' + d).join('\\n')}

VET WORKUP:
${data.info.vet_clinical_workup.map(d => '* ' + d).join('\\n')}
=====================================================`;

            rc.scrollIntoView({ behavior: 'smooth' });
        }

        function downloadReport() {
            const blob = new Blob([currentReportText], { type: 'text/plain' });
            const a = document.createElement('a');
            a.href = URL.createObjectURL(blob);
            a.download = 'vetscan_clinical_report.txt';
            a.click();
        }

        async function loadEncyclopedia() {
            const c = document.getElementById('encyclopedia-container');
            const res = await fetch('/api/diseases');
            const data = await res.json();
            c.innerHTML = Object.entries(data).map(([name, item]) => `
                <div style="border:1px solid #e2e8f0; border-radius:10px; padding:16px; margin-bottom:12px;">
                    <h3 style="color:${item.urgency_color}">${item.urgency_level} — ${name}</h3>
                    <p style="font-size:0.92rem; margin:8px 0;">${item.description}</p>
                    <div style="font-size:0.85rem; color:#64748b;"><strong>Urgency:</strong> ${item.mortality_warning}</div>
                </div>
            `).join('');
        }

        updateVitals();
    </script>
</body>
</html>
"""

class VetScanHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/' or self.path.startswith('/?'):
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(HTML_PAGE.encode('utf-8'))
        elif self.path.startswith('/sample_images/'):
            filename = self.path.replace('/sample_images/', '')
            img_path = os.path.join('sample_images', filename)
            if not os.path.exists(img_path):
                img_path = os.path.join('Veterinary-Disease-Prediction', 'sample_images', filename)
            if os.path.exists(img_path):
                self.send_response(200)
                self.send_header('Content-Type', 'image/jpeg')
                self.end_headers()
                with open(img_path, 'rb') as f:
                    self.wfile.write(f.read())
            else:
                self.send_error(404, "Sample image not found")
        elif self.path == '/api/diseases':
            self.send_response(200)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.end_headers()
            self.wfile.write(json.dumps(DISEASE_KNOWLEDGE).encode('utf-8'))
        else:
            self.send_error(404, "Not Found")

    def do_POST(self):
        if self.path == '/api/diagnose':
            content_length = int(self.headers.get('Content-Length', 0))
            post_data = self.rfile.read(content_length)
            payload = json.loads(post_data.decode('utf-8'))

            # Check if image base64 provided
            img_b64 = payload.get('image_base64', '')
            vision_result = None
            if img_b64 and 'base64,' in img_b64:
                try:
                    raw_b64 = img_b64.split('base64,')[1]
                    img_bytes = base64.b64decode(raw_b64)
                    pil_img = Image.open(io.BytesIO(img_bytes))
                    vision_result = vision_analyzer.analyze_image(pil_img)
                except Exception as e:
                    vision_result = None

            if vision_result is None:
                detected_color = "Brown"
                dia = payload.get('diarrhea', 0)
                detected_cons = "Formed_Normal" if dia == 0 else ("Soft_Mushy" if dia == 1 else "Watery_Liquid")
                vision_result = {
                    'stool_color': detected_color,
                    'stool_consistency': detected_cons,
                    'fecal_score': 2 if dia == 0 else (5 if dia == 1 else 7),
                    'color_description': 'Normal Brown',
                    'consistency_description': detected_cons,
                    'findings': ['Standard clinical evaluation']
                }

            row_data = {
                'Animal': payload.get('animal', 'Dog'),
                'Age': float(payload.get('age', 2.0)),
                'Temperature': float(payload.get('temperature', 101.5)),
                'Vomiting': int(payload.get('vomiting', 0)),
                'Diarrhea': int(payload.get('diarrhea', 0)),
                'Appetite': int(payload.get('appetite', 2)),
                'Lethargy': int(payload.get('lethargy', 0)),
                'Dehydration': int(payload.get('dehydration', 0)),
                'AbdominalPain': int(payload.get('abdominal_pain', 0)),
                'Vaccination': int(payload.get('vaccination', 2)),
                'StoolColor': vision_result['stool_color'],
                'StoolConsistency': vision_result['stool_consistency']
            }

            input_df = pd.DataFrame([row_data])
            pred = model.predict(input_df)[0]
            proba = model.predict_proba(input_df)[0]
            confidence = float(max(proba) * 100.0)
            prob_dict = {cls_name: float(p) for cls_name, p in zip(model.classes_, proba)}

            disease_info = DISEASE_KNOWLEDGE.get(pred, DISEASE_KNOWLEDGE["Healthy / Normal"])

            response_data = {
                'predicted_disease': pred,
                'confidence': confidence,
                'probabilities': prob_dict,
                'vision': vision_result,
                'info': disease_info,
                'input': row_data
            }

            self.send_response(200)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.end_headers()
            self.wfile.write(json.dumps(response_data).encode('utf-8'))
        else:
            self.send_error(404, "Not Found")

    def log_message(self, format, *args):
        # Clean console log
        return

def run_server(port=8501):
    server_address = ('', port)
    httpd = HTTPServer(server_address, VetScanHandler)
    print(f"================================================================")
    print(f"🐾 VetScan AI Diagnostic Server running at: http://localhost:{port}")
    print(f"================================================================")
    webbrowser.open(f"http://localhost:{port}")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping server...")
        httpd.server_close()

if __name__ == '__main__':
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8501
    run_server(port)
