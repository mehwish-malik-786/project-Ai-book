from langdetect import detect, LangDetectException
from typing import List


class LanguageDetector:
    @staticmethod
    def detect_language(text: str) -> str:
        """Detect the language of the input text."""
        try:
            detected_lang = detect(text)
            return detected_lang
        except LangDetectException:
            # Default to English if detection fails
            return "en"

    @staticmethod
    def detect_language_safe(text: str, default: str = "en") -> str:
        """Safely detect the language of the input text with a default fallback."""
        try:
            detected_lang = detect(text)
            return detected_lang
        except LangDetectException:
            return default

    @staticmethod
    def is_supported_language(text: str, supported_languages: List[str]) -> bool:
        """Check if the detected language is in the list of supported languages."""
        detected_lang = LanguageDetector.detect_language_safe(text)
        return detected_lang in supported_languages

    @staticmethod
    def get_language_name(lang_code: str) -> str:
        """Get the full name of a language from its code."""
        language_names = {
            "en": "English",
            "ur": "Urdu",
            "es": "Spanish",
            "fr": "French",
            "de": "German",
            "it": "Italian",
            "pt": "Portuguese",
            "ru": "Russian",
            "ja": "Japanese",
            "ko": "Korean",
            "zh-cn": "Chinese (Simplified)",
            "zh-tw": "Chinese (Traditional)",
            "ar": "Arabic",
            "hi": "Hindi",
            "bn": "Bengali",
            "pa": "Punjabi",
            "te": "Telugu",
            "ta": "Tamil",
            "ml": "Malayalam"
        }
        return language_names.get(lang_code, lang_code)