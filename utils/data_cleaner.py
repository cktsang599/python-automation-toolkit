import re
import json
from typing import Any, Dict, Optional

class DataCleaner:
    """
    A utility class to sanitize and normalize scraped data.
    Focuses on currency parsing, HTML tag stripping, and structure validation.
    """
    
    @staticmethod
    def clean_currency(price_str: str) -> Optional[float]:
        """Extracts numerical value from strings like '$1,299.99' or '¥899'."""
        if not price_str:
            return None
        try:
            # Remove currency symbols and commas
            clean_str = re.sub(r'[^\d.]', '', price_str)
            return float(clean_str)
        except ValueError:
            return None

    @staticmethod
    def strip_html(text: str) -> str:
        """Removes residual HTML tags and normalizes whitespace."""
        clean_text = re.sub(r'<[^>]+>', '', text)
        return " ".join(clean_text.split())

    @staticmethod
    def normalize_entry(raw_data: Dict[str, Any]) -> Dict[str, Any]:
        """Standardizes a raw scraped entry for database insertion."""
        return {
            "title": DataCleaner.strip_html(raw_data.get("title", "N/A")),
            "price": DataCleaner.clean_currency(raw_data.get("price", "0")),
            "url": raw_data.get("url", "").strip().lower(),
            "is_valid": bool(raw_data.get("title") and raw_data.get("price"))
        }

if __name__ == "__main__":
    sample = {"title": "<h1>MacBook Pro</h1>", "price": "$14,999.00 ", "url": "HTTPS://Example.com"}
    print(json.dumps(DataCleaner.normalize_entry(sample), indent=2))