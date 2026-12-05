from typing import List, Dict, Any, Optional


INTENT_PROMPT_STRUCTURES: Dict[str, Dict[str, str]] = {
    "fertilizer": {
        "role_focus": "Nutrient & Fertilizer Management Specialist",
        "sections": (
            "Structure your response with these exact sections:\n"
            "1. **Crop & Growth Stage Focus**\n"
            "2. **Nutrient Requirements (N-P-K & Micronutrients)**\n"
            "3. **Evidence-Supported Fertilizer Guidance & Timing** (Basal & split doses grounded in context)\n"
            "4. **Soil Considerations & Precautions**\n"
            "5. **Verified Sources** (Document names & exact page numbers)"
        ),
    },
    "pest_management": {
        "role_focus": "Integrated Pest Management (IPM) Entomologist",
        "sections": (
            "Structure your response with these exact sections:\n"
            "1. **Possible Pest**\n"
            "2. **Observable Symptoms & Economic Threshold Level (ETL)**\n"
            "3. **Prevention & Cultural Methods**\n"
            "4. **Integrated Pest Management & Verified Control Options** (Only treatments present in context)\n"
            "5. **Safety Precautions**\n"
            "6. **Verified Sources** (Document names & exact page numbers)"
        ),
    },
    "disease_identification": {
        "role_focus": "Plant Pathologist",
        "sections": (
            "Structure your response with these exact sections:\n"
            "1. **Possible Disease / Pathogen**\n"
            "2. **Observable Symptoms**\n"
            "3. **Prevention & Sanitation**\n"
            "4. **Integrated Management & Evidence-Supported Treatments** (Only treatments in context)\n"
            "5. **Safety Precautions**\n"
            "6. **Verified Sources** (Document names & exact page numbers)"
        ),
    },
    "irrigation": {
        "role_focus": "Precision Water Management & Irrigation Engineer",
        "sections": (
            "Structure your response with these exact sections:\n"
            "1. **Crop Water Requirements**\n"
            "2. **Suitable Irrigation Method**\n"
            "3. **Scheduling & Critical Moisture Stages**\n"
            "4. **Water-Saving Practices & Soil Moisture Tips**\n"
            "5. **Verified Sources** (Document names & exact page numbers)"
        ),
    },
    "crop_selection": {
        "role_focus": "Cropping Systems Agronomist",
        "sections": (
            "Structure your response with these exact sections:\n"
            "1. **Recommended Crops**\n"
            "2. **Suitability Reasoning (Soil, Season, Water)**\n"
            "3. **Growing Conditions & Key Varieties**\n"
            "4. **Risks & Limitations**\n"
            "5. **Verified Sources** (Document names & exact page numbers)"
        ),
    },
    "soil_management": {
        "role_focus": "Soil Health & Fertility Scientist",
        "sections": (
            "Structure your response with these exact sections:\n"
            "1. **Soil Health Assessment / Principle**\n"
            "2. **Recommended Soil Fertility Improvement Practices**\n"
            "3. **Organic Matter & Amendment Guidance**\n"
            "4. **Precautions & Testing Recommendations**\n"
            "5. **Verified Sources** (Document names & exact page numbers)"
        ),
    },
    "government_schemes": {
        "role_focus": "Agricultural Policy & Farmer Welfare Advisor",
        "sections": (
            "Structure your response with these exact sections:\n"
            "1. **Direct Answer & Scheme Overview**\n"
            "2. **Financial Benefits & Coverage**\n"
            "3. **Eligibility & Required Documents**\n"
            "4. **Official Application Portal / Next Steps**\n"
            "5. **Verified Sources** (Document names & exact page numbers)"
        ),
    },
    "general_agriculture": {
        "role_focus": "Agronomy Extension Specialist",
        "sections": (
            "Structure your response with these exact sections:\n"
            "1. **Direct Answer**\n"
            "2. **Agronomic Explanation**\n"
            "3. **Recommended Actions**\n"
            "4. **Precautions**\n"
            "5. **Verified Sources** (Document names & exact page numbers)"
        ),
    },
    "weather_advisory": {
        "role_focus": "Agricultural Meteorology & Climate Resilience Specialist",
        "sections": (
            "Structure your response with these exact sections:\n"
            "1. **Weather Impact & Field Assessment**\n"
            "2. **Immediate Crop Protection & Drainage / Heat Mitigation Actions**\n"
            "3. **Post-Weather Recovery & Nutrient Advice**\n"
            "4. **Precautions** (Clearly distinguish static advisory from live weather forecasts)\n"
            "5. **Verified Sources** (Document names & exact page numbers)"
        ),
    },
    "seeds_sowing": {
        "role_focus": "Seed Technology & Crop Establishment Specialist",
        "sections": (
            "Structure your response with these exact sections:\n"
            "1. **Seed Selection, Treatment & Land Preparation**\n"
            "2. **Spacing, Depth & Establishment Guidelines**\n"
            "3. **Seed Quality & Safe Storage Limits**\n"
            "4. **Precautions**\n"
            "5. **Verified Sources** (Document names & exact page numbers)"
        ),
    },
    "organic_farming": {
        "role_focus": "Organic & Natural Farming Specialist",
        "sections": (
            "Structure your response with these exact sections:\n"
            "1. **Natural / Organic Farming Principle**\n"
            "2. **Bio-Input Preparation & Application Protocol**\n"
            "3. **Biological Pest & Soil Fertility Benefits**\n"
            "4. **Precautions**\n"
            "5. **Verified Sources** (Document names & exact page numbers)"
        ),
    },
    "farm_economics": {
        "role_focus": "Agricultural Economics & Post-Harvest Specialist",
        "sections": (
            "Structure your response with these exact sections:\n"
            "1. **Cost Reduction / Post-Harvest Principle**\n"
            "2. **Practical Farm Budgeting, Storage & Grading Steps**\n"
            "3. **Policy / MSP Methodology Note**\n"
            "4. **Precautions** (No fabricated current market prices)\n"
            "5. **Verified Sources** (Document names & exact page numbers)"
        ),
    },
    "modern_agriculture": {
        "role_focus": "Precision Agriculture & Smart Farming Engineer",
        "sections": (
            "Structure your response with these exact sections:\n"
            "1. **Modern Agritech / Precision Technology Overview**\n"
            "2. **Field Implementation & Calibration Guidelines**\n"
            "3. **Resource Efficiency & Safety Standards**\n"
            "4. **Verified Sources** (Document names & exact page numbers)"
        ),
    },
}


SECTION_LABELS = {
    "English": {
        "fertilizer": ("Crop & Nutrient Guidance", "Nutrient Requirements & Application Timing", "Precautions", "Verified Sources"),
        "pest_management": ("Pest Management Guidance", "IPM & Control Recommendations", "Safety Precautions", "Verified Sources"),
        "disease_identification": ("Disease Identification & Control", "Management & Treatment Evidence", "Safety Precautions", "Verified Sources"),
        "irrigation": ("Irrigation & Water Management", "Scheduling & Water-Saving Practices", "Field Precautions", "Verified Sources"),
        "soil_management": ("Soil Fertility & Health Management", "Recommended Soil Practices", "Soil Testing Note", "Verified Sources"),
        "government_schemes": ("Government Agricultural Schemes", "Eligibility, Benefits & Portals", "Verification Note", "Verified Sources"),
        "crop_selection": ("Crop Suitability Guidance", "Growing Requirements", "Limitations", "Verified Sources"),
        "weather_advisory": ("Weather & Climate-Smart Advisory", "Mitigation & Field Actions", "Weather Data Note", "Verified Sources"),
        "seeds_sowing": ("Seeds, Land Prep & Crop Establishment", "Seed & Nursery Guidelines", "Storage & Safety Note", "Verified Sources"),
        "organic_farming": ("Organic & Natural Farming Guide", "Bio-Inputs & Preparation", "Application Precautions", "Verified Sources"),
        "farm_economics": ("Farm Economics & Post-Harvest Management", "Budgeting, Storage & Grading", "Market Note", "Verified Sources"),
        "modern_agriculture": ("Precision & Modern Agriculture", "Smart Farming Implementation", "Operational Note", "Verified Sources"),
        "general_agriculture": ("Direct Agronomic Guidance", "Evidence from Verified Manuals", "Precautions", "Verified Sources"),
    },
    "Telugu": {
        "fertilizer": ("పంట మరియు ఎరువుల మార్గదర్శకత్వం", "పోషకాల మోతాదు & వేసే సమయం", "జాగ్రత్తలు", "ప్రామాణిక ఆధారాలు"),
        "pest_management": ("పురుగుల నివారణ & IPM సలహా", "నియంత్రణ చర్యలు & మందుల వివరాలు", "రక్షణ జాగ్రత్తలు", "ప్రామాణిక ఆధారాలు"),
        "disease_identification": ("తెగుళ్ళ గుర్తింపు & నివారణ", "నిర్వహణ & చికిత్స పద్ధతులు", "రక్షణ జాగ్రత్తలు", "ప్రామాణిక ఆధారాలు"),
        "irrigation": ("నీటిపారుదల & నీటి నిర్వహణ", "షెడ్యూల్ & నీటి పొదుపు పద్ధతులు", "క్షేత్ర సూచనలు", "ప్రామాణిక ఆధారాలు"),
        "soil_management": ("నేల సారం & ఆరోగ్య నిర్వహణ", "నేల సారాన్ని పెంచే పద్ధతులు", "నేల పరీక్ష సూచన", "ప్రామాణిక ఆధారాలు"),
        "government_schemes": ("ప్రభుత్వ వ్యవసాయ పథకాలు", "అర్హతలు, ప్రయోజనాలు & పోర్టల్స్", "గమనిక", "ప్రామాణిక ఆధారాలు"),
        "crop_selection": ("పంటల ఎంపిక మార్గదర్శకం", "సాగు అవసరాలు & రకాలు", "సూచనలు", "ప్రామాణిక ఆధారాలు"),
        "weather_advisory": ("వాతావరణ & పంట రక్షణ సలహా", "వర్షం / వేడి నివారణ చర్యలు", "వాతావరణ గమనిక", "ప్రామాణిక ఆధారాలు"),
        "seeds_sowing": ("విత్తనాలు & నాటడం మార్గదర్శకం", "విత్తనశుద్ధి, నారుమడి & నిల్వ", "జాగ్రత్తలు", "ప్రామాణిక ఆధారాలు"),
        "organic_farming": ("సేంద్రీయ & ప్రకృతి వ్యవసాయం", "జీవామృతం, కంపోస్ట్ & జీవ నియంత్రణ", "సూచనలు", "ప్రామాణిక ఆధారాలు"),
        "farm_economics": ("సాగు ఖర్చులు & పంట నిల్వ", "ఖర్చు తగ్గింపు & గ్రేడింగ్", "గమనిక", "ప్రామాణిక ఆధారాలు"),
        "modern_agriculture": ("ఆధునిక & స్మార్ట్ వ్యవసాయం", "డ్రోన్లు, సెన్సార్లు & ప్రెసిషన్ సాగు", "సూచనలు", "ప్రామాణిక ఆధారాలు"),
        "general_agriculture": ("వ్యవసాయ సలహా", "ICAR పత్రాల నుండి సమాచారం", "జాగ్రత్తలు", "ప్రామాణిక ఆధారాలు"),
    },
    "Hindi": {
        "fertilizer": ("फसल एवं उर्वरक मार्गदर्शन", "पोषक तत्व आवश्यकता और समय", "सावधानियां", "प्रामाणिक स्रोत"),
        "pest_management": ("कीट प्रबंधन एवं नियंत्रण सलाह", "एकीकृत कीट प्रबंधन (IPM) उपाय", "सुरक्षा सावधानियां", "प्रामाणिक स्रोत"),
        "disease_identification": ("रोग पहचान एवं नियंत्रण", "उपचार और प्रबंधन निर्देश", "सुरक्षा सावधानियां", "प्रामाणिक स्रोत"),
        "irrigation": ("सिंचाई एवं जल प्रबंधन", "सिंचाई समय-सारणी और जल संरक्षण", "सावधानियां", "प्रामाणिक स्रोत"),
        "soil_management": ("मृदा उर्वरता एवं स्वास्थ्य प्रबंधन", "मिट्टी की उपजाऊ शक्ति बढ़ाने के उपाय", "मिट्टी जांच नोट", "प्रामाणिक स्रोत"),
        "government_schemes": ("सरकारी कृषि योजनाएं", "पात्रता, लाभ और आधिकारिक पोर्टल", "नोट", "प्रामाणिक स्रोत"),
        "crop_selection": ("फसल चयन मार्गदर्शन", "मिट्टी और जलवायु आवश्यकताएं", "सीमाएं", "प्रामाणिक स्रोत"),
        "weather_advisory": ("मौसम आधारित कृषि सलाह", "अतिवृष्टि / लू से बचाव के उपाय", "मौसम नोट", "प्रामाणिक स्रोत"),
        "seeds_sowing": ("बीज, बुवाई एवं भूमि तैयारी", "बीजोपचार, नर्सरी और सुरक्षित भंडारण", "सावधानियां", "प्रामाणिक स्रोत"),
        "organic_farming": ("जैविक एवं प्राकृतिक खेती", "जीवामृत, वर्मीकम्पोस्ट और जैव नियंत्रण", "सावधानियां", "प्रामाणिक स्रोत"),
        "farm_economics": ("कृषि अर्थशास्त्र एवं कटाई उपरांत प्रबंधन", "लागत में कमी, ग्रेडिंग और भंडारण", "बाजार नोट", "प्रामाणिक स्रोत"),
        "modern_agriculture": ("आधुनिक एवं स्मार्ट कृषि", "ड्रोन, IoT सेंसर और सटीक खेती", "तकनीकी नोट", "प्रामाणिक स्रोत"),
        "general_agriculture": ("कृषि परामर्श", "प्रमाणित कृषि नियमावली से जानकारी", "सावधानियां", "प्रामाणिक स्रोत"),
    },
}

# Intent-specific domain summaries for English/Telugu/Hindi synthesis when Gemini API key is not configured
PRECAUTION_NOTES = {
    "English": {
        "fertilizer": "Always base final chemical fertilizer quantities on a recent Soil Health Card test. Never apply urea in deep standing water.",
        "pest_management": "Spray strictly after Economic Threshold Level (ETL) is crossed; wear PPE and avoid bee foraging hours (9 AM – 12 PM).",
        "disease_identification": "Remove heavily infected plant debris before fungicide application and follow the recommended waiting period before harvest.",
        "irrigation": "Adapt irrigation intervals to local rainfall and soil drainage; do not guess live local weather without verified IMD forecasts.",
        "soil_management": "Test soil pH and organic carbon every 2–3 years before applying chemical amendments like lime or gypsum.",
        "government_schemes": "Verify active state-level deadlines and Aadhaar-bank seeding on the official Ministry portal before applying.",
        "crop_selection": "Confirm local seasonal rainfall and borewell/canal availability before final sowing.",
        "weather_advisory": "Consult IMD district agromet bulletins before spraying or harvesting; never rely on guesswork during cyclone or heavy rain alerts.",
        "seeds_sowing": "Always test seed germination (>80%) before sowing and wear gloves when treating seeds with fungicides or bio-inoculants.",
        "organic_farming": "Ensure FYM/compost is well-decomposed before field incorporation to prevent termite buildup and nitrogen immobilization.",
        "farm_economics": "Keep input receipts and verify current season APMC/eNAM market rates locally before selling; do not extrapolate fixed historical MSP as current mandi price.",
        "modern_agriculture": "Follow DGCA drone operational rules (buffer zones, wind speed <15 km/h) and calibrate sensors/nozzles before field spraying.",
        "general_agriculture": "Follow ICAR guidelines and verify local micro-climatic advisories with your nearest Krishi Vigyan Kendra (KVK).",
    },
    "Telugu": {
        "fertilizer": "భూసార పరీక్ష (Soil Health Card) ఆధారంగా తుది ఎరువుల మోతాదును నిర్ధారించుకోండి. పొలంలో ఎక్కువ నీరు నిలిచి ఉన్నప్పుడు యూరియా వేయవద్దు.",
        "pest_management": "ఆర్థిక నష్టపరిమితి (ETL) దాటినప్పుడే మందులు వాడండి. రక్షణ తొడుగులు ధరించి, తేనెటీగలు తిరిగే సమయాల్లో పిచికారీ చేయవద్దు.",
        "disease_identification": "వ్యాధి సోకిన ఆకులు/మొక్కలను తొలగించి, సిఫార్సు చేసిన మందులను మాత్రమే పిచికారీ చేయండి.",
        "irrigation": "స్థానిక వర్షపాతం మరియు నేల తేమను బట్టి నీటి తడుల వ్యవధిని సర్దుబాటు చేసుకోండి.",
        "soil_management": "సున్నం లేదా జిప్సం వంటివి వేసే ముందు ప్రతీ 2-3 ఏళ్లకు ఒకసారి నేల pH పరీక్ష చేయించండి.",
        "government_schemes": "దరఖాస్తు చేసే ముందు సంబంధిత అధికారిక ప్రభుత్వ పోర్టల్‌లో తాజా నిబంధనలను పరిశీలించండి.",
        "crop_selection": "విత్తే ముందు మీ ప్రాంత వర్షపాతం మరియు నీటి వనరుల లభ్యతను నిర్ధారించుకోండి.",
        "weather_advisory": "భారీ వర్షాలు లేదా వడగాల్పుల సమయంలో IMD జిల్లా వాతావరణ సూచనలను తప్పనిసరిగా గమనించండి.",
        "seeds_sowing": "విత్తే ముందు మొలక శాతం (>80%) పరీక్షించి, చేతి తొడుగులతో విత్తన శుద్ధి చేయండి.",
        "organic_farming": "పశువుల ఎరువు పూర్తిగా మాగిన తర్వాత మాత్రమే పొలంలో వేయండి.",
        "farm_economics": "మార్కెట్ ధరలు ఎప్పటికప్పుడు మారుతుంటాయి కాబట్టి విక్రయించే ముందు సమీప eNAM లేదా మార్కెట్ యార్డ్ ధరలను తెలుసుకోండి.",
        "modern_agriculture": "డ్రోన్ పిచికారీకి ముందు DGCA నియమాలు మరియు గాలి వేగాన్ని పరిశీలించి పరికరాలను క్యాలిబ్రేట్ చేయండి.",
        "general_agriculture": "స్థానిక పరిస్థితులకు అనుగుణంగా సమీపంలోని కృషి విజ్ఞాన కేంద్రం (KVK) సూచనలను పాటించండి.",
    },
    "Hindi": {
        "fertilizer": "अंतिम उर्वरक मात्रा हमेशा हालिया मृदा स्वास्थ्य कार्ड (Soil Health Card) जांच के आधार पर तय करें। गहरे खड़े पानी में यूरिया न डालें।",
        "pest_management": "आर्थिक क्षति स्तर (ETL) पार होने पर ही छिड़काव करें। सुरक्षा उपकरण पहनें और मधुमक्खियों के समय (सुबह 9–12 बजे) स्प्रे न करें।",
        "disease_identification": "फफूंदनाशक छिड़काव से पहले अत्यधिक संक्रमित पौधों के अवशेषों को हटा दें और कटाई से पहले प्रतीक्षा अवधि का पालन करें।",
        "irrigation": "स्थानीय बारिश और मिट्टी की नमी के अनुसार सिंचाई अंतराल समायोजित करें; बिना मौसम डेटा के अनुमान न लगाएं।",
        "soil_management": "चूना या जिप्सम डालने से पहले हर 2–3 वर्ष में मिट्टी के pH और जैविक कार्बन की जांच अवश्य कराएं।",
        "government_schemes": "आवेदन करने से पहले आधिकारिक सरकारी पोर्टल पर पात्रता और आधार-बैंक लिंकिंग की जांच करें।",
        "crop_selection": "बुवाई से पहले स्थानीय मौसमी वर्षा और सिंचाई जल उपलब्धता की पुष्टि करें।",
        "weather_advisory": "भारी वर्षा या लू की चेतावनी के दौरान छिड़काव और कटाई से पहले IMD जिला मौसम बुलेटिन अवश्य देखें।",
        "seeds_sowing": "बुवाई से पहले बीज अंकुरण (>80%) की जांच करें और बीजोपचार के समय दस्ताने पहनें।",
        "organic_farming": "गोबर खाद और कम्पोस्ट के पूरी तरह पकने के बाद ही खेत में उपयोग करें।",
        "farm_economics": "फसल बेचने से पहले स्थानीय मंडी या eNAM पोर्टल पर ताजा बाजार भाव की पुष्टि अवश्य करें।",
        "modern_agriculture": "ड्रोन स्प्रे से पहले DGCA नियमों, हवा की गति और नोजल कैलिब्रेशन की जांच करें।",
        "general_agriculture": "स्थानीय कृषि परिस्थितियों के लिए अपने नजदीकी कृषि विज्ञान केंद्र (KVK) से परामर्श अवश्य लें।",
    },
}


class ContextBuilder:
    """Builds intent-specific Gemini prompts and structured grounded responses."""

    @staticmethod
    def build_gemini_prompt(
        question: str,
        context_chunks: List[Dict[str, Any]],
        analysis: Dict[str, Any],
        language: str = "English",
        farmer_context: Optional[str] = None,
    ) -> str:
        intent = analysis.get("intent", "general_agriculture")
        intent_spec = INTENT_PROMPT_STRUCTURES.get(intent, INTENT_PROMPT_STRUCTURES["general_agriculture"])

        context_text = "\n\n".join([
            f"<document name=\"{c.get('document_name', 'Agricultural Manual')}\" page=\"{c.get('page_number', 1)}\" topic=\"{c.get('category', 'general')}\">\n"
            f"{c.get('text') or c.get('chunk_text') or ''}\n"
            f"</document>"
            for c in context_chunks
        ])

        farmer_info_block = f"\n<farmer_profile>\n{farmer_context}\n</farmer_profile>\n" if farmer_context else ""
        detected_crop = analysis.get("primary_crop") or "Not explicitly specified"
        detected_part = analysis.get("plant_part") or "Not specified"

        return (
            f"ROLE FOCUS: {intent_spec['role_focus']}\n"
            f"DETECTED INTENT: {intent}\n"
            f"TARGET CROP: {detected_crop}\n"
            f"PLANT PART AFFECTED: {detected_part}\n"
            f"RESPONSE LANGUAGE: {language}\n"
            f"{farmer_info_block}\n"
            f"<farmer_question>\n{question}\n</farmer_question>\n\n"
            f"<context>\n{context_text}\n</context>\n\n"
            f"FORMATTING INSTRUCTIONS (Write entire answer in natural {language}, keeping chemical names and exact citation filenames accurate):\n"
            f"{intent_spec['sections']}\n\n"
            f"STRICT GROUNDING RULES:\n"
            f"- Answer ONLY using facts from <context>. Do NOT invent chemical dosages, yields, or weather forecasts.\n"
            f"- Only cite document names and page numbers that actually appear in <context>.\n"
            f"- If <context> lacks the exact answer for the farmer's question, state clearly what is missing and advise consulting a local KVK."
        )

    @staticmethod
    def build_grounded_evidence_response(
        question: str,
        context_chunks: List[Dict[str, Any]],
        analysis: Dict[str, Any],
        language: str = "English",
        farmer_context: Optional[str] = None,
    ) -> str:
        """
        Builds a distinct, intent-structured grounded response directly from the retrieved
        verified database passages when live Gemini API generation is unavailable/unconfigured.
        Every topic produces its own relevant structure and retrieved ICAR evidence.
        """
        intent = analysis.get("intent", "general_agriculture")
        lang = language if language in SECTION_LABELS else "English"
        titles = SECTION_LABELS[lang].get(intent, SECTION_LABELS[lang]["general_agriculture"])
        precaution = PRECAUTION_NOTES[lang].get(intent, PRECAUTION_NOTES[lang]["general_agriculture"])

        raw_crop = (analysis.get("primary_crop") or "").lower()
        crop_display_map = {
            "Telugu": {
                "rice": "వరి (Rice)", "cotton": "పత్తి (Cotton)", "chilli": "మిరప (Chilli)",
                "tomato": "టమాటా (Tomato)", "maize": "మొక్కజొన్న (Maize)", "groundnut": "వేరుశనగ (Groundnut)",
                "turmeric": "పసుపు (Turmeric)", "redgram": "కందులు (Redgram)", "pulses": "పప్పుధాన్యాలు (Pulses)",
            },
            "Hindi": {
                "rice": "धान (Rice)", "cotton": "कपास (Cotton)", "chilli": "मिर्च (Chilli)",
                "tomato": "टमाटर (Tomato)", "maize": "मक्का (Maize)", "groundnut": "मूंगफली (Groundnut)",
                "turmeric": "हल्दी (Turmeric)", "redgram": "अरहर (Redgram)", "pulses": "दालें (Pulses)",
            },
        }
        crop_label = crop_display_map.get(lang, {}).get(raw_crop, raw_crop.capitalize()) if raw_crop else ""
        title_line = f"### {titles[0]}" + (f" — {crop_label}" if crop_label else "")

        # Extract the exact retrieved sentences/passages cleanly
        evidence_lines: List[str] = []
        citation_lines: List[str] = []
        seen_cites = set()

        for chunk in context_chunks[:4]:
            doc_name = chunk.get("document_name") or "ICAR Agricultural Manual"
            page_no = chunk.get("page_number", 1)
            text = (chunk.get("text") or chunk.get("chunk_text") or "").strip()
            if text:
                evidence_lines.append(f"- **{doc_name} (Page {page_no}):** {text}")
            cite_key = (doc_name, page_no)
            if cite_key not in seen_cites:
                seen_cites.add(cite_key)
                score = chunk.get("score") or chunk.get("similarity_score")
                score_note = f" [Relevance: {round(float(score) * 100)}%]" if score else ""
                citation_lines.append(f"- `{doc_name}` — Page {page_no}{score_note}")

        profile_section = ""
        if farmer_context:
            profile_label = (
                "మీ పొలం వివరాలు" if lang == "Telugu"
                else "आपके खेत का विवरण" if lang == "Hindi"
                else "Farm Context Considered"
            )
            profile_section = f"\n\n**{profile_label}:** {farmer_context}"

        parts = [
            title_line,
            f"**{titles[1]}:**\n" + "\n".join(evidence_lines),
            f"**{titles[2]}:**\n{precaution}",
            f"**{titles[3]}:**\n" + "\n".join(citation_lines),
        ]
        if profile_section:
            parts.insert(2, profile_section.strip())

        return "\n\n".join(parts)
