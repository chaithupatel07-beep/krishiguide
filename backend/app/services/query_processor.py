import re
from typing import Dict, Any, Optional
from app.services.intent_detection import IntentDetector
from app.services.security_service import SecurityService


TELUGU_RANGE = re.compile(r"[\u0C00-\u0C7F]")
DEVANAGARI_RANGE = re.compile(r"[\u0900-\u097F]")

# Multilingual agricultural term enrichment for cross-lingual English embedding retrieval
CROSS_LINGUAL_EXPANSIONS: Dict[str, str] = {
    # Telugu terms
    "వరి": "rice paddy",
    "పత్తి": "cotton",
    "మిరప": "chilli",
    "టమాటా": "tomato",
    "టమోటా": "tomato",
    "మొక్కజొన్న": "maize corn",
    "వేరుశనగ": "groundnut peanut",
    "ఎరువు": "fertilizer nutrient urea dap mop npk",
    "ఎరువులు": "fertilizer nutrient urea dap mop npk",
    "యూరియా": "urea nitrogen fertilizer",
    "పురుగు": "pest insect control ipm",
    "తెగులు": "disease management symptom control",
    "కాండం తొలుచు పురుగు": "stem borer dead heart",
    "నీరు": "irrigation water scheduling drip",
    "నీటిపారుదల": "irrigation water scheduling drip",
    "నేల": "soil fertility pH organic carbon",
    "సారం": "soil fertility organic matter green manure",
    "పథకం": "government scheme subsidy pm-kisan pmfby",
    # Hindi terms
    "धान": "rice paddy",
    "चावल": "rice paddy",
    "कपास": "cotton",
    "मिर्च": "chilli",
    "टमाटर": "tomato",
    "मक्का": "maize corn",
    "मूंगफली": "groundnut peanut",
    "उर्वरक": "fertilizer nutrient urea dap mop npk",
    "खाद": "fertilizer manure organic fym",
    "यूरिया": "urea nitrogen fertilizer",
    "कीट": "pest insect control ipm",
    "रोग": "disease management symptom control",
    "तना छेदक": "stem borer dead heart",
    "सिंचाई": "irrigation water scheduling drip",
    "पानी": "irrigation water saving",
    "मिट्टी": "soil fertility pH organic carbon",
    "उर्वरता": "soil fertility organic matter green manure",
    "योजना": "government scheme subsidy pm-kisan pmfby",
}


class QueryProcessor:
    """
    Validates, sanitizes, extracts intent/entities, resolves target language,
    and constructs an enriched semantic retrieval query.
    """

    @staticmethod
    def resolve_language(question: str, requested_language: Optional[str]) -> str:
        # Preserve explicit non-English preference from UI switcher
        if requested_language:
            req = requested_language.strip().lower()
            if "telugu" in req or req == "te":
                return "Telugu"
            if "hindi" in req or req == "hi":
                return "Hindi"

        # Auto-detect script if user typed directly in Telugu or Hindi
        if TELUGU_RANGE.search(question):
            return "Telugu"
        if DEVANAGARI_RANGE.search(question):
            return "Hindi"
        return "English"

    @staticmethod
    def build_search_query(question: str, analysis: Dict[str, Any]) -> str:
        parts = [question.strip()]

        # Add cross-lingual English keywords for any matched Telugu/Hindi terms
        for term, eng_gloss in CROSS_LINGUAL_EXPANSIONS.items():
            if term in question:
                parts.append(eng_gloss)

        if analysis.get("primary_crop"):
            parts.append(analysis["primary_crop"])
            if analysis["primary_crop"] == "rice":
                parts.append("paddy")

        intent = analysis.get("intent")
        if intent == "fertilizer":
            parts.append("fertilizer nutrient NPK dosage urea DAP MOP")
        elif intent == "pest_management":
            parts.append("pest insect IPM control spray")
        elif intent == "disease_identification":
            parts.append("disease pathogen symptoms fungicide management")
        elif intent == "irrigation":
            parts.append("irrigation water requirement drip sprinkler scheduling")
        elif intent == "soil_management":
            parts.append("soil fertility health organic carbon green manure pH")
        elif intent == "government_schemes":
            parts.append("government scheme subsidy PM-KISAN PMFBY PMKSY")
        elif intent == "crop_selection":
            parts.append("crop suitability soil season package of practices")
        elif intent == "seeds_sowing":
            parts.append("seed treatment germination storage moisture land preparation spacing")
        elif intent == "organic_farming":
            parts.append("organic natural farming jeevamrutham biofertilizer vermicompost biological control")
        elif intent == "farm_economics":
            parts.append("cultivation cost budgeting storage post-harvest grading packaging MSP")
        elif intent == "modern_agriculture":
            parts.append("precision agriculture drone IoT sensor greenhouse hydroponics")
        elif intent == "weather_advisory":
            parts.append("rainfall flood drainage heat stress frost climate-smart agriculture")

        if analysis.get("plant_part"):
            parts.append(analysis["plant_part"])

        # Deduplicate words while keeping order
        seen = set()
        tokens = []
        for chunk in " ".join(parts).split():
            low = chunk.lower()
            if low not in seen:
                seen.add(low)
                tokens.append(chunk)
        return " ".join(tokens)

    @staticmethod
    def process(
        question: str,
        user_id: int = 0,
        language: Optional[str] = "English",
        explicit_crop: Optional[str] = None,
    ) -> Dict[str, Any]:
        # 1. Security & sanitization
        clean_question = SecurityService.validate_and_sanitize_query(question)

        # 2. Rate limiting
        client_tag = f"user_{user_id}" if user_id > 0 else "guest_farmer"
        SecurityService.check_rate_limit(client_tag)

        # 3. Resolve language & analyze intent
        target_language = QueryProcessor.resolve_language(clean_question, language)
        analysis = IntentDetector.analyze(
            clean_question,
            explicit_crop=explicit_crop,
            explicit_language=target_language,
        )

        # 4. Build retrieval-optimized search query
        search_query = QueryProcessor.build_search_query(clean_question, analysis)

        return {
            "clean_question": clean_question,
            "search_query": search_query,
            "language": target_language,
            "analysis": analysis,
        }
