import numpy as np
from PIL import Image, ImageStat, ImageFilter

class StoolVisionAnalyzer:
    """
    Veterinary Computer Vision Analyzer for fecal/stool images:
    - Smart background subtraction (isolates feces from grass, tile, pee pads, concrete)
    - Dominant color profile classification (Red/Bloody, Black/Melena, Yellow/Steatorrhea, Green, Pale/Clay, Brown)
    - Bristol / Purina Fecal Consistency Scoring (Score 1 to 7)
    - Mucus / fluid sheen detection
    - Clinical risk stratification & diagnostic alerts
    """

    def __init__(self):
        pass

    def segment_feces_foreground(self, np_img: np.ndarray):
        """
        Segments the stool foreground by estimating background color from border margins.
        """
        h, w, _ = np_img.shape
        border_thickness = max(4, min(h, w) // 16)
        
        # Border samples (top, bottom, left, right)
        top = np_img[:border_thickness, :, :]
        bottom = np_img[-border_thickness:, :, :]
        left = np_img[:, :border_thickness, :]
        right = np_img[:, -border_thickness:, :]
        
        border_pixels = np.concatenate([
            top.reshape(-1, 3),
            bottom.reshape(-1, 3),
            left.reshape(-1, 3),
            right.reshape(-1, 3)
        ], axis=0)
        
        bg_color = np.median(border_pixels, axis=0)
        
        # Color distance from estimated background
        diff = np_img - bg_color
        dist = np.sqrt(np.sum(diff ** 2, axis=2))
        
        # Dynamic threshold based on background variance
        bg_std = np.std(border_pixels)
        threshold = max(24.0, bg_std * 1.3)
        
        fg_mask = dist > threshold
        fg_count = np.sum(fg_mask)
        total_pixels = h * w
        
        if fg_count < (total_pixels * 0.04) or fg_count > (total_pixels * 0.96):
            # Center 60% crop
            y1, y2 = int(h * 0.2), int(h * 0.8)
            x1, x2 = int(w * 0.2), int(w * 0.8)
            center_mask = np.zeros((h, w), dtype=bool)
            center_mask[y1:y2, x1:x2] = True
            fg_mask = center_mask
            
        return fg_mask, bg_color

    def analyze_image(self, pil_image: Image.Image) -> dict:
        """
        Processes a PIL image of feces and returns comprehensive visual metrics and findings.
        """
        img_rgb = pil_image.convert("RGB")
        target_size = (256, 256)
        img_resized = img_rgb.resize(target_size)
        np_img = np.array(img_resized, dtype=np.float32)
        
        # Segment foreground feces
        fg_mask, bg_color = self.segment_feces_foreground(np_img)
        fg_pixels = np_img[fg_mask]
        
        if len(fg_pixels) == 0:
            fg_pixels = np_img.reshape(-1, 3)
            
        r = fg_pixels[:, 0]
        g = fg_pixels[:, 1]
        b = fg_pixels[:, 2]
        
        mean_r = float(np.mean(r))
        mean_g = float(np.mean(g))
        mean_b = float(np.mean(b))
        brightness = (mean_r + mean_g + mean_b) / 3.0
        
        # Convert to HSV space
        hsv_img = np.array(img_resized.convert("HSV"), dtype=np.float32)
        h_fg = hsv_img[fg_mask, 0] * 360.0 / 255.0
        s_fg = hsv_img[fg_mask, 1] * 100.0 / 255.0
        v_fg = hsv_img[fg_mask, 2] * 100.0 / 255.0
        
        mean_h = float(np.mean(h_fg)) if len(h_fg) > 0 else 30.0
        mean_s = float(np.mean(s_fg)) if len(s_fg) > 0 else 50.0
        mean_v = float(np.mean(v_fg)) if len(v_fg) > 0 else 50.0

        rg_ratio = mean_r / (mean_g + 1e-5)
        rb_ratio = mean_r / (mean_b + 1e-5)

        # Precise fresh blood ratio: True Red Hue (<15 deg or >345 deg) with high saturation and sufficient brightness
        blood_pixels = ((h_fg < 15.0) | (h_fg > 345.0)) & (s_fg > 38.0) & (v_fg > 20.0)
        blood_ratio = float(np.mean(blood_pixels)) if len(blood_pixels) > 0 else 0.0

        # Puddle coverage (fraction of frame covered by stool)
        fg_coverage = float(np.sum(fg_mask) / (target_size[0] * target_size[1]))

        # Color Classification
        color_category = "Brown"
        color_description = "Normal Brown (Standard fecal bile stercobilin)"
        color_risk = "Normal / Mild"

        if blood_ratio > 0.15 or (rg_ratio > 2.2 and mean_h < 18.0):
            color_category = "Red_Bloody"
            color_description = "Hemorrhagic / Blood Present (Hematochezia - Lower GI Bleed)"
            color_risk = "CRITICAL: Urgent veterinary attention needed (Parvovirus, HGE/AHDS, severe colitis)"
        elif mean_v < 32.0 and blood_ratio < 0.05:
            color_category = "Black_Melena"
            color_description = "Black Melena / Tarry Stool (Digested Blood - Upper GI Bleed / Ulcers)"
            color_risk = "HIGH RISK: Possible gastric ulceration, internal hemorrhage, or severe hookworms"
        elif mean_v > 68.0 and rb_ratio > 2.5 and mean_h > 40.0 and mean_h < 65.0:
            color_category = "Yellow_Orange"
            color_description = "Mustard Yellow / Greasy (Steatorrhea / Malabsorption)"
            color_risk = "MODERATE: Associated with Giardia, rapid transit, or biliary dysfunction"
        elif mean_g > (mean_r + 15) and mean_g > (mean_b + 10) and mean_h >= 70.0 and mean_h <= 160.0:
            color_category = "Green"
            color_description = "Greenish Feces (Rapid intestinal passage, bile pigment, or plant/toxin)"
            color_risk = "MODERATE: Hypermotility, ingested grass, or toxic exposure"
        elif mean_v > 65.0 and mean_s < 20.0:
            color_category = "Pale_Clay"
            color_description = "Pale / Clay-colored (Acholic / Lack of bile pigments)"
            color_risk = "HIGH RISK: Hepatic insufficiency, bile duct obstruction, or EPI"

        # Texture and Consistency Analysis
        gray_img = img_rgb.convert("L").resize((128, 128))
        edge_img = gray_img.filter(ImageFilter.FIND_EDGES)
        edge_stat = ImageStat.Stat(edge_img)
        edge_density = float(edge_stat.mean[0])

        # Consistency Classification & Purina Fecal Score (1 to 7)
        if fg_coverage > 0.26 or color_category == "Red_Bloody" or (color_category == "Brown" and fg_coverage > 0.28):
            fecal_score = 7
            consistency_category = "Watery_Liquid"
            consistency_desc = "Score 7: Watery diarrhea, completely unformed liquid pooling"
            hydration_alert = "Severe dehydration risk: Rapid fluid loss requires urgent IV/fluid therapy"
        elif fg_coverage > 0.16 or color_category in ["Yellow_Orange", "Black_Melena"]:
            fecal_score = 6
            consistency_category = "Soft_Mushy"
            consistency_desc = "Score 6: Mushy / Pudding-like, no definite shape, high moisture"
            hydration_alert = "Moderate dehydration risk: Monitor water intake and electrolyte balance"
        elif edge_density > 45.0 and brightness < 70 and fg_coverage < 0.08:
            fecal_score = 1
            consistency_category = "Hard_Dry"
            consistency_desc = "Score 1: Bullet-like hard, dry pellets, obstipation sign"
            hydration_alert = "Constipation / Chronic dehydration indicator: Increase hydration & fiber"
        else:
            fecal_score = 2
            consistency_category = "Formed_Normal"
            consistency_desc = "Score 2-3: Well-formed, segmented firm log, healthy gut transit"
            hydration_alert = "Normal hydration status: Stool moisture within physiological limits"

        # Mucus & Sheen detection
        sheen_pixels = (r > 195) & (g > 195) & (b > 195)
        sheen_ratio = float(np.mean(sheen_pixels))
        mucus_present = sheen_ratio > 0.035

        # Visual diagnostic notes
        findings = []
        findings.append(f"Visual Color: {color_description}")
        findings.append(f"Fecal Score: {consistency_desc}")
        
        if color_category == "Red_Bloody":
            findings.append("🚨 HEMORRHAGIC ALERT: Frank red blood detected in fecal matrix. Typical for Parvovirus, AHDS/HGE, or heavy hookworm burden.")
        elif color_category == "Black_Melena":
            findings.append("⚠️ MELENA ALERT: Dark tarry feces indicates digested blood from upper gastrointestinal tract (stomach or duodenum).")
        elif color_category == "Yellow_Orange":
            findings.append("🟡 MALABSORPTION ALERT: Yellowish greasy appearance consistent with Giardiasis or exocrine pancreatic insufficiency.")
        elif color_category == "Green":
            findings.append("🟢 TRANSIT ALERT: Greenish coloration suggests hypermotile small intestinal transit or possible ingestion of rodenticide/toxic dyes.")
            
        if mucus_present:
            findings.append("💧 Mucus Coating: Visible gelatinous sheen indicating large bowel colonic irritation or parasitic inflammation.")
            
        findings.append(f"💦 Hydration Assessment: {hydration_alert}")

        return {
            "stool_color": color_category,
            "stool_consistency": consistency_category,
            "fecal_score": fecal_score,
            "color_description": color_description,
            "consistency_description": consistency_desc,
            "color_risk": color_risk,
            "dehydration_risk": hydration_alert,
            "mucus_detected": mucus_present,
            "findings": findings,
            "metrics": {
                "blood_ratio": round(blood_ratio, 3),
                "rg_ratio": round(rg_ratio, 2),
                "rb_ratio": round(rb_ratio, 2),
                "mean_h": round(mean_h, 1),
                "mean_v": round(mean_v, 1),
                "feces_coverage": round(fg_coverage, 3),
                "edge_density": round(edge_density, 1),
                "brightness": round(brightness, 1)
            }
        }
