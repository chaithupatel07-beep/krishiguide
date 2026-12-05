import re
from typing import Dict, Any, List, Optional


CROP_SYNONYMS: Dict[str, List[str]] = {
    "rice": ["rice", "paddy", "dhan", "వరి", "ధాన్యం", "धान", "चावल"],
    "cotton": ["cotton", "kapas", "bt cotton", "పత్తి", "कपास"],
    "chilli": ["chilli", "chillies", "chili", "pepper", "capsicum", "mirchi", "మిరప", "మిర్చి", "मिर्च"],
    "tomato": ["tomato", "tomatoes", "టమాటా", "టమోటా", "टमाटर"],
    "maize": ["maize", "corn", "makka", "మొక్కజొన్న", "मक्का"],
    "groundnut": ["groundnut", "peanut", "moongfali", "వేరుశనగ", "మూంగ్‌ఫలి", "मूंगफली"],
    "turmeric": ["turmeric", "haldi", "pasupu", "పసుపు", "हल्दी"],
    "redgram": ["redgram", "red gram", "pigeonpea", "pigeon pea", "arhar", "tur", "కందులు", "अरहर", "तूर"],
    "wheat": ["wheat", "gehu", "గోధుమ", "गेहूं"],
    "soybean": ["soybean", "soya", "సోయాబీన్", "सोयाबीन"],
    "sugarcane": ["sugarcane", "cane", "చెరకు", "गन्ना"],
    "mango": ["mango", "మామిడి", "आम"],
    "pulses": ["pulses", "pulse", "green gram", "black gram", "bengal gram", "moong", "urad", "chickpea", "పెసర", "మినుము", "दाल", "मूंग", "उड़द"],
    "vegetables": ["vegetable", "vegetables", "okra", "brinjal", "onion", "కూరగాయలు", "सब्जियां"],
}

PLANT_PART_KEYWORDS: Dict[str, List[str]] = {
    "roots": ["root", "roots", "collar", "wilt", "damping", "వేరు", "వేర్లు", "जड़", "जड़ें"],
    "stem": ["stem", "shoot", "stalk", "borer", "dead heart", "hole", "కాండం", "तना"],
    "leaves": ["leaf", "leaves", "foliage", "curl", "curling", "spot", "blight", "rust", "streak", "ఆకు", "ఆకులు", "पत्ती", "पत्तियां"],
    "flowers": ["flower", "flowers", "blossom", "panicle", "rosette", "tassel", "పూత", "పువ్వు", "फूल"],
    "fruits": ["fruit", "fruits", "pod", "pods", "boll", "bolls", "cob", "berry", "కాయ", "కాయలు", "फल", "टिंडा"],
    "seeds": ["seed", "seeds", "seedling", "germination", "విత్తనం", "విత్తనాలు", "बीज"],
}

INTENT_KEYWORDS: Dict[str, List[str]] = {
    "pest_management": [
        "pest", "pests", "insect", "insects", "borer", "borers", "worm", "worms", "armyworm",
        "bollworm", "thrips", "mite", "mites", "whitefly", "whiteflies", "aphid", "aphids",
        "jassid", "jassids", "hopper", "bph", "beetle", "larva", "larvae", "caterpillar",
        "trap", "traps", "pheromone", "ipm", "insecticide", "pesticide", "pesticides", "spray",
        "control pest", "పురుగు", "పురుగులు", "తెగులు నివారణ", "कीट", "सुंडी", "इल्ली", "नियंत्रण",
    ],
    "disease_identification": [
        "disease", "diseases", "fungus", "fungal", "bacterial", "virus", "viral", "blight",
        "blast", "wilt", "rot", "anthracnose", "rust", "mildew", "leaf curl", "spot", "spots",
        "lesion", "lesions", "die-back", "damping off", "fungicide", "symptom", "symptoms",
        "diagnose", "affecting", "వ్యాధి", "వ్యాధులు", "తెగులు", "తెగుళ్ళు", "మచ్చ", "कुళ్ళు",
        "रोग", "बीमारी", "बीमारियां", "झुलसा", "गलन", "लक्षण",
    ],
    "fertilizer": [
        "fertilizer", "fertilizers", "fertiliser", "fertilisers", "nutrient", "nutrients",
        "urea", "dap", "mop", "potash", "npk", "nitrogen", "phosphorus", "potassium",
        "zinc", "gypsum", "manure", "basal", "top dress", "dosage", "dose", "micronutrient",
        "biofertilizer", "biofertilizers", "fym",
        "ఎరువు", "ఎరువులు", "యూరియా", "డిఎపి", "పోషక", "उर्वरक", "खाद", "यूरिया", "डीएपी",
    ],
    "irrigation": [
        "irrigation", "irrigations", "water", "watering", "drip", "sprinkler", "flood",
        "furrow", "awd", "moisture", "schedule", "scheduling", "save water", "water saving",
        "drought", "evapotranspiration", "నీరు", "నీటిపారుదల", "బిందు", "డ్రిప్",
        "सिंचाई", "पानी", "टपक", "ड्रिप",
    ],
    "soil_management": [
        "soil", "soils", "fertility", "ph", "organic carbon", "salinity", "alkaline", "acidic",
        "lime", "soil health", "green manure", "humus", "loamy", "black soil", "red soil",
        "alluvial", "నేల", "మట్టి", "సారం", "मिट्टी", "मृदा", "उर्वरता",
    ],
    "crop_selection": [
        "recommend crop", "recommend crops", "which crop", "best crop", "suitable crop",
        "grow in", "sow in", "crop selection", "kharif", "rabi", "zaid", "summer crop",
        "variety", "varieties", "ఏ పంట", "పంట ఎంపిక", "फसल चुनें", "कौन सी फसल",
    ],
    "government_schemes": [
        "scheme", "schemes", "subsidy", "subsidies", "loan", "loans", "insurance",
        "pm-kisan", "pmkisan", "pmfby", "pmksy", "smam", "soil health card",
        "government", "yojana", "dbt", "benefit", "benefits", "eligibility",
        "పథకం", "పథకాలు", "సబ్సిడీ", "భీమా", "ప్రభుత్వ", "योजना", "योजनाएं", "सब्सिडी", "बीमा", "सरकारी",
    ],
    "weather_advisory": [
        "weather", "rain", "rainfall", "excessive rainfall", "heavy rain", "temperature",
        "heatwave", "heat stress", "frost", "frost injury", "winter crops", "cold wave",
        "monsoon", "delayed monsoon", "contingency", "dry spell", "dry spells",
        "humidity", "flood", "waterlogging",
        "forecast", "climate", "climate-smart", "meghdoot", "damini", "imd", "agromet",
        "cyclone", "lightning", "వాతావరణం", "వర్షం", "अतिवृष्टि", "मौसम", "बारिश", "तापमान",
    ],
    "seeds_sowing": [
        "seed", "seeds", "seed treatment", "germination", "store seeds", "seed storage",
        "nursery", "transplanting", "direct sowing", "seed rate", "spacing", "prepare land",
        "land preparation", "before sowing", "విత్తనం", "విత్తనాలు", "నారుమడి", "बीज", "नर्सरी", "बुवाई",
    ],
    "organic_farming": [
        "organic", "natural farming", "jeevamrutham", "jeevamrutha", "beejamrutham",
        "ghanajeevamrutham", "panchagavya", "vermicompost", "compost", "without excessive chemical",
        "bio-control", "biological pest", "neem cake", "nske", "pkvy", "pgs", "conversion period",
        "సేంద్రీయ", "జీవామృతం", "जैविक", "जीवामृत", "प्राकृतिक खेती",
    ],
    "farm_economics": [
        "cost", "costs", "cultivation cost", "reduce cultivation", "budget", "budgeting",
        "labour", "profit", "msp", "marketing", "post-harvest", "grading", "sorting", "packaging",
        "store grain", "storage", "godown", "enam", "e-nam", "agmark", "agmarknet", "mandi",
        "fpo", "chc", "custom hiring", "benefit-cost", "bcr",
        "kharchu", "ఖర్చు", "లాభం", "లాగత్", "लागत", "बजट", "भंडारण",
    ],
    "modern_agriculture": [
        "precision", "drone", "drones", "iot", "sensor", "sensors", "smart farming",
        "greenhouse", "hydroponics", "protected cultivation", "mechanization", "ai in agriculture",
        "డ్రోన్", "సెన్సార్", "ड्रोन", "सेंसर", "ग्रीनहाउस", "हाइड्रोपोनिक्स",
    ],
}

SOIL_KEYWORDS: Dict[str, List[str]] = {
    "Black cotton soil": ["black soil", "black cotton", "vertisol", "నల్ల రేగడి", "काली मिट्टी"],
    "Red sandy loam": ["red soil", "red sandy", "red loam", "ఎర్ర నేల", "लाल मिट्टी"],
    "Alluvial soil": ["alluvial", "river silt", "ఒండ్రు నేల", "जलोढ़ मिट्टी"],
    "Clay loam": ["clay", "clay loam", "heavy soil", "బంకమట్టి", "दोमट"],
    "Sandy soil": ["sandy", "light soil", "ఇసుక నేల", "रेतीली मिट्टी"],
}

SEASON_KEYWORDS: Dict[str, List[str]] = {
    "Kharif": ["kharif", "monsoon", "rainy", "ఖరీఫ్", "వర్షాకాలం", "खरीफ"],
    "Rabi": ["rabi", "winter", "రబీ", "शरद", "रबी"],
    "Zaid": ["zaid", "summer", "యాసంగి", "వేసవి", "जायद", "गर्मी"],
}


class IntentDetector:
    """Extracts agricultural intent, crops, plant parts, soil, season, and problem context."""

    @staticmethod
    def detect_crops(text: str, explicit_crop: Optional[str] = None) -> List[str]:
        combined = f"{explicit_crop or ''} {text}".lower()
        found: List[str] = []
        for canonical, variants in CROP_SYNONYMS.items():
            for v in variants:
                # Use word boundary for ASCII tokens; substring for Indic scripts
                if v.isascii():
                    if re.search(rf"\b{re.escape(v)}\b", combined):
                        if canonical not in found:
                            found.append(canonical)
                        break
                else:
                    # Match Indic script crop token only at word start (so Telugu 'వివరించండి' does not match 'వరి')
                    if re.search(rf"(?:^|[^\u0900-\u097F\u0C00-\u0C7F]){re.escape(v)}", combined):
                        if canonical not in found:
                            found.append(canonical)
                        break
        return found

    @staticmethod
    def detect_plant_part(text: str) -> Optional[str]:
        lowered = text.lower()
        for part, kws in PLANT_PART_KEYWORDS.items():
            for kw in kws:
                if kw in lowered:
                    return part
        return None

    @staticmethod
    def detect_soil_type(text: str) -> Optional[str]:
        lowered = text.lower()
        for soil, kws in SOIL_KEYWORDS.items():
            if any(kw in lowered for kw in kws):
                return soil
        return None

    @staticmethod
    def detect_season(text: str) -> Optional[str]:
        lowered = text.lower()
        for season, kws in SEASON_KEYWORDS.items():
            if any(kw in lowered for kw in kws):
                return season
        return None

    @staticmethod
    def detect_intent(text: str) -> Dict[str, Any]:
        lowered = text.lower()
        scores: Dict[str, int] = {intent: 0 for intent in INTENT_KEYWORDS}

        for intent, keywords in INTENT_KEYWORDS.items():
            for kw in keywords:
                if kw.isascii():
                    if re.search(rf"\b{re.escape(kw)}\b", lowered):
                        scores[intent] += 2 if " " in kw else 1
                else:
                    if kw in lowered:
                        scores[intent] += 2

        # Disambiguate pest vs disease when both appear
        best_intent = "general_agriculture"
        best_score = 0
        for intent, sc in scores.items():
            if sc > best_score:
                best_score = sc
                best_intent = intent

        # Map intent to RAG topic category for precision filtering
        category_map = {
            "pest_management": "pest",
            "disease_identification": "pest",
            "fertilizer": "fertilizer",
            "irrigation": "irrigation",
            "soil_management": "soil",
            "crop_selection": "crop",
            "government_schemes": "scheme",
            "weather_advisory": "weather",
            "seeds_sowing": "seeds",
            "organic_farming": "organic",
            "farm_economics": "economics",
            "modern_agriculture": "modern",
            "general_agriculture": "general",
        }

        return {
            "intent": best_intent,
            "confidence": min(0.98, 0.55 + (best_score * 0.12)) if best_score > 0 else 0.45,
            "scores": scores,
            "topic_category": category_map.get(best_intent, "general"),
        }

    @staticmethod
    def analyze(
        question: str,
        explicit_crop: Optional[str] = None,
        explicit_language: Optional[str] = None,
    ) -> Dict[str, Any]:
        intent_info = IntentDetector.detect_intent(question)
        crops = IntentDetector.detect_crops(question, explicit_crop=explicit_crop)
        plant_part = IntentDetector.detect_plant_part(question)
        soil_type = IntentDetector.detect_soil_type(question)
        season = IntentDetector.detect_season(question)

        return {
            "intent": intent_info["intent"],
            "intent_confidence": intent_info["confidence"],
            "topic_category": intent_info["topic_category"],
            "crops": crops,
            "primary_crop": crops[0] if crops else None,
            "plant_part": plant_part,
            "soil_type": soil_type,
            "season": season,
            "language": explicit_language or "English",
        }
