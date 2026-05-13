import time
import functools

class TokenManager:
    def __init__(self):
        self._token = None
        self._expires_at = 0

    def get_token(self):
        """模拟获取并缓存 Token，如果过期则刷新"""
        if time.time() >= self._expires_at:
            print("[Utils] Refreshing Access Token...")
            self._token = "new_bearer_token_xyz_2026"
            self._expires_at = time.time() + 3600  # 1小时后过期
        return self._token

def authenticated_request(func):
    """使用装饰器自动注入 Token"""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        token_manager = TokenManager()
        token = token_manager.get_token()
        kwargs['headers'] = {"Authorization": f"Bearer {token}"}
        return func(*args, **kwargs)
    return wrapper

@authenticated_request
def call_external_api(url, headers=None):
    print(f"Calling {url} with headers: {headers}")

if __name__ == "__main__":
    call_external_api("https://api.tessorix.com/v1/user")