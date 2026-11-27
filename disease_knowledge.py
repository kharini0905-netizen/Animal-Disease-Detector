"""
Comprehensive Veterinary Knowledge Base for Disease Triage, First-Aid, and Clinical Guidance.
"""

DISEASE_KNOWLEDGE = {
    "Canine Parvovirus": {
        "urgency_level": "🚨 CRITICAL EMERGENCY",
        "urgency_color": "#D32F2F",
        "urgency_badge": "danger",
        "description": "Canine Parvovirus (CPV-2) is a highly contagious, life-threatening viral disease primarily affecting puppies and unvaccinated dogs. It attacks rapidly dividing cells in the intestinal crypts and bone marrow, causing severe hemorrhagic gastroenteritis, sepsis, and immunosuppression.",
        "mortality_warning": "Without prompt intensive veterinary care, mortality rates exceed 90%. With early aggressive hospitalization, survival rates improve to 80-90%.",
        "key_symptoms": [
            "Foul-smelling, profuse watery or hemorrhagic (bloody) diarrhea",
            "Severe persistent vomiting & inability to keep fluids down",
            "High fever (103-106°F) or hypothermia in late septic shock (<99°F)",
            "Extreme lethargy, depression, refusal to stand or interact",
            "Rapid, life-threatening dehydration and hollow sunken eyes"
        ],
        "first_aid_dos": [
            "Transport IMMEDIATELY to an emergency veterinary hospital.",
            "Keep the puppy warm and wrapped in clean blankets on the way to the clinic.",
            "Isolate from all other dogs immediately — virus is extremely resilient in the environment.",
            "Bring a fresh sample of the stool (or a photo) in a sealed bag for instant SNAP testing."
        ],
        "first_aid_donts": [
            "DO NOT attempt force-feeding food or large volumes of water by mouth (triggers more vomiting).",
            "DO NOT give human medications (No Paracetamol, Tylenol, Ibuprofen, Pepto-Bismol).",
            "DO NOT delay veterinary care — every hour without IV fluid support drastically reduces survival."
        ],
        "vet_clinical_workup": [
            "In-clinic Fecal Parvovirus Antigen SNAP Test (results in 10 minutes)",
            "Complete Blood Count (CBC) to check for severe leukopenia / neutropenia",
            "PCV / Total Protein (TS) to evaluate hemoconcentration and dehydration",
            "Blood glucose and electrolyte panel (hypokalemia and hypoglycemia are common)"
        ],
        "standard_treatments": [
            "Intravenous balanced crystalloid fluid resuscitation (e.g. LRS / Normosol-R) + potassium supplementation",
            "Injectable Antiemetics: Maropitant (Cerenia) and/or Ondansetron",
            "Broad-spectrum IV antibiotic therapy to prevent bacterial translocation & sepsis (e.g., Ampicillin/Sulbactam or Enrofloxacin/Cefazolin)",
            "Nutritional support (early enteral feeding via nasogastric tube once vomiting is controlled)",
            "Pain management (Buprenorphine or Maropitant)"
        ]
    },

    "Feline Panleukopenia": {
        "urgency_level": "🚨 CRITICAL EMERGENCY",
        "urgency_color": "#D32F2F",
        "urgency_badge": "danger",
        "description": "Feline Panleukopenia Virus (FPV / Feline Distemper) is a severe parvoviral infection in cats and kittens that destroys intestinal lining and white blood cells, causing catastrophic gastrointestinal failure and immunosuppression.",
        "mortality_warning": "High mortality rate in kittens under 1 year of age. Requires immediate 24-hour hospitalization.",
        "key_symptoms": [
            "Severe bloody or watery diarrhea with high foul odor",
            "Repeated vomiting and sitting hunched over water bowls without drinking",
            "Marked fever followed by sudden hypothermia",
            "Severe dehydration, third eyelid protrusion, and complete anorexia"
        ],
        "first_aid_dos": [
            "Rush to an emergency veterinary hospital immediately.",
            "Keep the kitten warm with a safe hot water bottle wrapped in towels.",
            "Strict quarantine away from all other cats (virus persists on fomites for months)."
        ],
        "first_aid_donts": [
            "DO NOT force liquid into mouth if cat is nauseous or collapsed (risk of aspiration).",
            "DO NOT administer human anti-diarrheal or analgesic drugs."
        ],
        "vet_clinical_workup": [
            "Feline Parvo / Panleukopenia Antigen SNAP Test",
            "CBC showing severe profound leukopenia (<2,000 WBC/uL)",
            "Blood gas, glucose, and serum electrolyte analysis"
        ],
        "standard_treatments": [
            "Aggressive IV fluid therapy with electrolyte and dextrose correction",
            "Injectable antiemetics and gut motility support",
            "Broad-spectrum parenteral antibiotics to fight secondary bacterial sepsis",
            "Plasma or whole blood transfusions in severely anemic/hypoproteinemic kittens"
        ]
    },

    "Acute Hemorrhagic Diarrhea (HGE/AHDS)": {
        "urgency_level": "🚨 CRITICAL EMERGENCY",
        "urgency_color": "#D32F2F",
        "urgency_badge": "danger",
        "description": "Acute Hemorrhagic Diarrhea Syndrome (AHDS, formerly known as HGE) is a sudden, potentially fatal syndrome in dogs characterized by acute mucosal necrosis, sudden onset of raspberry jam-like bloody diarrhea, and severe hemoconcentration.",
        "mortality_warning": "Hypovolemic shock can occur within hours if IV fluids are not administered promptly.",
        "key_symptoms": [
            "Sudden explosive bloody diarrhea resembling raspberry jam or pure red blood",
            "Vomiting (frequently precedes diarrhea by a few hours)",
            "Severe abdominal cramping, restlessness, and profound weakness",
            "Rapid dehydration and pale, tacky mucous membranes"
        ],
        "first_aid_dos": [
            "Immediate emergency clinic presentation.",
            "Keep dog calm and warm during transit.",
            "Note exact time when bloody diarrhea first appeared."
        ],
        "first_aid_donts": [
            "DO NOT wait to see if it improves by morning — hemoconcentration progresses very rapidly.",
            "DO NOT give over-the-counter NSAIDs or human painkillers."
        ],
        "vet_clinical_workup": [
            "Immediate PCV (Packed Cell Volume) check — typically elevated to 55-65% or higher",
            "Total Protein (TP) measurement (often normal or low despite elevated PCV)",
            "Parvovirus testing to rule out CPV",
            "Abdominal ultrasound to rule out foreign body obstruction or intussusception"
        ],
        "standard_treatments": [
            "Rapid IV crystalloid boluses and rehydration to bring PCV down below 50%",
            "Pain relief (Buprenorphine or Methadone)",
            "Maropitant for nausea and anti-inflammatory gut effect",
            "Bland digestible gastrointestinal diet once stable"
        ]
    },

    "Giardiasis / Parasitic Enteritis": {
        "urgency_level": "🟡 MODERATE RISK",
        "urgency_color": "#F57C00",
        "urgency_badge": "warning",
        "description": "Giardiasis is a protozoan parasitic infection of the small intestine (*Giardia duodenalis*) that impairs nutrient and fat absorption, resulting in pale, foul-smelling, fatty/mucus-laden loose stools.",
        "mortality_warning": "Generally not fatal if treated, but chronic infection causes severe weight loss, dehydration, and malnourishment.",
        "key_symptoms": [
            "Pale, yellowish, or clay-colored mushy stool with greasy sheen",
            "Frequent loose stools with copious clear or white mucus",
            "Flatulence, borborygmi (rumbling stomach), and mild abdominal discomfort",
            "Intermittent diarrhea that waxes and wanes over several weeks",
            "Weight loss despite normal or ravenous appetite"
        ],
        "first_aid_dos": [
            "Schedule a veterinary appointment within 24-48 hours.",
            "Collect a fresh stool sample in a clean container for fecal testing.",
            "Bathe the animal regularly (especially hindquarters) to prevent re-ingestion of cysts during grooming.",
            "Wash food and water bowls with hot soapy water daily."
        ],
        "first_aid_donts": [
            "DO NOT let pet drink from stagnant puddles, lakes, or communal water sources.",
            "DO NOT let other household pets share the same litter box or feeding dishes.",
            "DO NOT self-medicate with unprescribed dewormers without fecal identification."
        ],
        "vet_clinical_workup": [
            "Fecal Flotation with Zinc Sulfate centrifugation for Giardia cysts",
            "In-clinic Giardia Antigen ELISA test",
            "Fecal direct smear examination under microscope for motile trophozoites"
        ],
        "standard_treatments": [
            "Fenbendazole (Panacur) orally once daily for 5-7 days",
            "Metronidazole (Flagyl) or combination Fenbendazole + Metronidazole protocol",
            "Highly digestible, high-fiber gastrointestinal diet",
            "Bathing on last day of treatment to remove infectious cysts from coat"
        ]
    },

    "Dietary Indiscretion / Acute Gastritis": {
        "urgency_level": "🟢 MILD TO MODERATE",
        "urgency_color": "#388E3C",
        "urgency_badge": "info",
        "description": "Dietary Indiscretion ('Garbage Gut') occurs when an animal eats spoiled food, foreign table scraps, excessive fat, or inert non-toxic items, causing temporary inflammation of the stomach and intestinal mucosa.",
        "mortality_warning": "Usually self-limiting within 24-48 hours with supportive care; seek vet help if foreign body obstruction or pancreatitis is suspected.",
        "key_symptoms": [
            "Sudden mild to moderate soft or watery diarrhea",
            "One or two episodes of vomiting containing undigested food or grass",
            "Mild lethargy but animal remains alert and responsive",
            "Normal or slightly reduced appetite, normal body temperature"
        ],
        "first_aid_dos": [
            "Offer small, frequent sips of fresh water or pet-safe electrolyte solution.",
            "Feed a bland diet: boiled shredded chicken breast (skinless/boneless) + plain white rice in small portions for 2-3 days.",
            "Add veterinary digestive probiotics (e.g. FortiFlora or Pro-Kolin) to meals.",
            "Transition back to normal pet food gradually over 4-5 days."
        ],
        "first_aid_donts": [
            "DO NOT give fatty, spicy, or seasoned human foods.",
            "DO NOT give bones, dairy products, or oily table scraps.",
            "DO NOT delay clinic visit if vomiting persists for more than 24 hours or blood appears."
        ],
        "vet_clinical_workup": [
            "Abdominal palpation to rule out painful abdomen, mass, or foreign body",
            "Abdominal radiographs (X-rays) if obstruction is suspected",
            "Serum lipase / Spec cPL test if acute pancreatitis is suspected"
        ],
        "standard_treatments": [
            "Subcutaneous or IV fluids if mildly dehydrated",
            "Oral gastrointestinal protectants and binders (Kaolin-Pectin or Montmorillonite)",
            "Injectable or oral Maropitant if nauseous",
            "Prescription bland GI therapeutic diet (e.g. Hill's i/d or Royal Canin Gastrointestinal)"
        ]
    },

    "Bacterial Enteritis (Salmonella/E. coli)": {
        "urgency_level": "⚠️ HIGH URGENCY",
        "urgency_color": "#E65100",
        "urgency_badge": "warning",
        "description": "Bacterial Enteritis is an acute bacterial infection of the intestines (frequently *Salmonella*, *Campylobacter*, or pathogenic *E. coli*) caused by raw meat ingestion, contaminated water, or spoiled feed. Zoonotic potential (can infect humans).",
        "mortality_warning": "Can lead to bacteremia, endotoxemia, and severe dehydration, especially in young or immunocompromised animals.",
        "key_symptoms": [
            "Watery, green, or blood-flecked diarrhea with foul putrid odor",
            "Fever (elevated body temperature 103-105°F)",
            "Abdominal pain, cramping, and tenesmus (straining to defecate)",
            "Moderate to severe lethargy, dehydration, and poor appetite"
        ],
        "first_aid_dos": [
            "Schedule veterinary consultation within 12-24 hours.",
            "Wear gloves when handling stool and wash hands thoroughly (zoonotic disease).",
            "Disinfect living areas, litter boxes, and kennels with diluted bleach.",
            "Keep isolated from children and elderly individuals."
        ],
        "first_aid_donts": [
            "DO NOT feed raw meat or unpasteurized dairy diets.",
            "DO NOT administer arbitrary human antibiotics (can worsen bacterial dysbiosis or create resistance)."
        ],
        "vet_clinical_workup": [
            "Fecal bacterial culture and antimicrobial susceptibility testing",
            "Fecal PCR gastrointestinal panel for pathogen identification",
            "Serum biochemistry and CBC to assess systemic inflammation"
        ],
        "standard_treatments": [
            "Supportive fluid therapy (IV or subcutaneous)",
            "Targeted antibiotic therapy only when systemically ill (e.g., Enrofloxacin or Amoxicillin-Clavulanate based on culture)",
            "Intestinal mucosal absorbents and multi-strain probiotics"
        ]
    },

    "Bovine Coccidiosis / Enteritis": {
        "urgency_level": "⚠️ HIGH URGENCY",
        "urgency_color": "#E65100",
        "urgency_badge": "warning",
        "description": "Bovine Coccidiosis (*Eimeria bovis* / *Eimeria zuernii*) is a protozoal disease of calves and cattle causing severe damage to the lining of the large intestine, resulting in hemorrhagic diarrhea and tenesmus.",
        "mortality_warning": "Can result in high calf mortality, severe weight loss, and secondary bacterial infections if untreated.",
        "key_symptoms": [
            "Watery, dark, or bloody diarrhea with mucus and intestinal casts",
            "Tenesmus (violent, persistent straining with tail arched)",
            "Sunken eyes, dehydration, rough hair coat, and loss of condition",
            "Anorexia, fever (103-105°F), and reluctance to move"
        ],
        "first_aid_dos": [
            "Isolate affected calf in a dry, clean, well-bedded pen immediately.",
            "Administer warm oral electrolyte solutions (oral rehydration therapy) between milk feedings.",
            "Call the farm veterinarian for herd diagnostics and coccidiostat administration.",
            "Clean and sanitize water troughs and feed bunks to prevent fecal contamination."
        ],
        "first_aid_donts": [
            "DO NOT keep sick calves crowded with healthy calves in muddy pens.",
            "DO NOT mix oral electrolytes directly into whole milk (give 2 hours apart)."
        ],
        "vet_clinical_workup": [
            "Fecal flotation (McMaster counting technique) to determine oocyst count (OPG)",
            "Post-mortem or mucosal scraping in severe herd outbreaks"
        ],
        "standard_treatments": [
            "Amprolium (Corid) or Toltrazuril (Baycox) / Diclazuril treatment",
            "Sulfamethazine or Sulfadimethoxine for coccidia and secondary bacterial infection",
            "Aggressive fluid therapy (oral or IV depending on dehydration status)"
        ]
    },

    "Enterotoxemia / Ruminal Acidosis": {
        "urgency_level": "🚨 CRITICAL EMERGENCY",
        "urgency_color": "#D32F2F",
        "urgency_badge": "danger",
        "description": "Enterotoxemia ('Overeating Disease' caused by *Clostridium perfringens* Type D) and Acute Ruminal Acidosis (grain overload) are acute, life-threatening metabolic diseases in small ruminants (goats, sheep) and cattle triggered by sudden high carbohydrate ingestion.",
        "mortality_warning": "Often fatal within hours due to lethal epsilon toxin release or acute systemic lactic acidosis.",
        "key_symptoms": [
            "Severe watery greenish or bloody diarrhea",
            "Severe abdominal colic (grinding teeth, vocalizing, kicking at abdomen)",
            "Neurological signs: staggering, head pressing, muscle tremors, opisthotonos",
            "Sudden recumbency (inability to stand), cold extremities, and shock"
        ],
        "first_aid_dos": [
            "Contact a large animal / livestock veterinarian IMMEDIATELY.",
            "Remove all grain, concentrate feeds, and lush pasture access immediately.",
            "Provide only clean, stemmy dry grass hay and fresh clean water.",
            "Keep the animal upright on its sternum to prevent bloat and aspiration."
        ],
        "first_aid_donts": [
            "DO NOT allow the animal to continue gorging on grains or rich forage.",
            "DO NOT lay the animal on its side (prevents eructation and causes fatal bloat)."
        ],
        "vet_clinical_workup": [
            "Rumen fluid pH testing (pH < 5.0 indicates severe ruminal acidosis)",
            "Fecal Gram stain showing massive proliferation of Clostridial rods",
            "Serum lactate and venous blood gas evaluation"
        ],
        "standard_treatments": [
            "Clostridium perfringens Type C & D Antitoxin administration",
            "Rumen evacuation / gastric lavage and oral sodium bicarbonate buffering",
            "IV sodium bicarbonate and isotonic fluid therapy for metabolic acidosis",
            "Thiamine (Vitamin B1) to prevent polioencephalomalacia (PEM)",
            "Vaccination of herd with CD&T vaccine once recovered"
        ]
    },

    "Healthy / Normal": {
        "urgency_level": "🟢 HEALTHY / NORMAL",
        "urgency_color": "#2E7D32",
        "urgency_badge": "success",
        "description": "The animal's clinical profile and fecal visual examination show healthy physiological parameters. Fecal consistency is well-formed (Purina Score 2-3), color is normal stercobilin brown, and vital indicators are within standard limits.",
        "mortality_warning": "No active disease detected. Routine preventative care is recommended.",
        "key_symptoms": [
            "Firm, segmented, well-formed brown stool with healthy moisture",
            "Normal body temperature, hydration, and mucosal pinkness",
            "Active, bright, alert, and responsive demeanor",
            "Good appetite and normal fluid intake"
        ],
        "first_aid_dos": [
            "Continue high-quality balanced diet appropriate for species and life stage.",
            "Maintain up-to-date core vaccinations (DHPP/Rabies for dogs, FVRCP/Rabies for cats, CD&T for goats/sheep).",
            "Perform regular routine deworming and veterinary check-ups (annually or bi-annually).",
            "Ensure continuous access to clean, fresh drinking water."
        ],
        "first_aid_donts": [
            "DO NOT make sudden abrupt changes in pet diet (gradually mix new food over 7 days).",
            "DO NOT skip annual veterinary wellness checks and fecal screenings."
        ],
        "vet_clinical_workup": [
            "Routine annual fecal floatation screening",
            "Annual heartworm and tick-borne disease panel",
            "Routine preventative dental and wellness evaluation"
        ],
        "standard_treatments": [
            "Preventative care: monthly flea/tick and heartworm prevention",
            "Vaccination boosters as per veterinary protocol",
            "Balanced species-specific nutrition"
        ]
    }
}

SPECIES_VITAL_RANGES = {
    "Dog": {"min_temp": 100.2, "max_temp": 102.8, "unit": "°F", "pulse": "60-140 bpm", "rr": "10-30 bpm"},
    "Cat": {"min_temp": 100.5, "max_temp": 102.5, "unit": "°F", "pulse": "140-220 bpm", "rr": "20-30 bpm"},
    "Cow": {"min_temp": 100.4, "max_temp": 103.1, "unit": "°F", "pulse": "40-80 bpm", "rr": "10-30 bpm"},
    "Goat": {"min_temp": 101.5, "max_temp": 104.0, "unit": "°F", "pulse": "70-90 bpm", "rr": "12-20 bpm"},
    "Horse": {"min_temp": 99.0, "max_temp": 101.5, "unit": "°F", "pulse": "28-44 bpm", "rr": "8-16 bpm"},
    "Sheep": {"min_temp": 102.0, "max_temp": 104.0, "unit": "°F", "pulse": "70-90 bpm", "rr": "12-20 bpm"}
}
