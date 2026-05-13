import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

def get_api_data(endpoint):
    """构建健壮的 API 采集器"""
    session = requests.Session()
    
    # 策略：设置自动重试机制
    retries = Retry(total=3, backoff_factor=1, status_forcelist=[500, 502, 503, 504])
    session.mount('https://', HTTPAdapter(max_retries=retries))
    
    headers = {
        "Accept": "application/json",
        "X-Requested-With": "XMLHttpRequest",
        "Referer": "https://example-platform.com/market"
    }

    try:
        response = session.get(endpoint, headers=headers, timeout=15)
        response.raise_for_status()
        
        raw_data = response.json()
        
        # 数据清洗逻辑
        cleaned_data = []
        for entry in raw_data.get("items", []):
            cleaned_data.append({
                "id": entry.get("uuid"),
                "name": entry.get("display_name", "").upper(),
                "price": float(entry.get("price_raw", 0)) / 100,
                "is_active": entry.get("status") == "active"
            })
        return cleaned_data

    except Exception as e:
        print(f"API Extraction Failed: {e}")
        return None

if __name__ == "__main__":
    url = "https://api.example-platform.com/v1/products"
    data = get_api_data(url)
    if data:
        print(f"Sample data: {data[0]}")