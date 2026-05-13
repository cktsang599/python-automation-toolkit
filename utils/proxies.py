import random
import requests
from typing import Optional, List

class ProxyManager:
    """
    Manages a pool of proxies with health checks and rotation logic.
    Ideal for bypassing IP-based rate limiting and geo-blocking.
    """
    def __init__(self, proxy_list: List[str]):
        self.proxies = proxy_list
        self.valid_proxies = []

    def get_random_proxy(self) -> Optional[dict]:
        """Returns a random proxy in the format required by requests."""
        if not self.proxies:
            return None
        proxy_url = random.choice(self.proxies)
        return {
            "http": f"http://{proxy_url}",
            "https": f"http://{proxy_url}"
        }

    def check_proxy_health(self, proxy_url: str) -> bool:
        """Validates if a proxy is still alive and functional."""
        test_url = "https://httpbin.org/ip"
        proxies = {"http": f"http://{proxy_url}", "https": f"http://{proxy_url}"}
        try:
            response = requests.get(test_url, proxies=proxies, timeout=5)
            return response.status_code == 200
        except Exception:
            return False

if __name__ == "__main__":
    # Example usage with mock proxy strings
    manager = ProxyManager(["127.0.0.1:8080", "192.168.1.1:3128"])
    print(f"Rotated Proxy: {manager.get_random_proxy()}")