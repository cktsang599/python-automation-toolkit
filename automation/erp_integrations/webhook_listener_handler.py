import hmac
import hashlib
import json

def verify_webhook_signature(payload: str, signature: str, secret: str) -> bool:
    """校验 Webhook 签名"""
    expected_sig = hmac.new(
        secret.encode(), 
        payload.encode(), 
        hashlib.sha256
    ).hexdigest()
    return hmac.compare_digest(expected_sig, signature)

def process_erp_webhook(raw_payload: str, signature: str):
    SECRET = "erp_webhook_secret_2026"
    
    if not verify_webhook_signature(raw_payload, signature, SECRET):
        raise ValueError("Unauthorized: Invalid Signature")

    data = json.loads(raw_payload)
    event_type = data.get("event")

    if event_type == "order.created":
        order_id = data["payload"]["order_id"]
        # 触发后续自动化逻辑，如通知仓库、更新库存
        return f"Order {order_id} processed successfully."
    
    return "Event ignored."

# 测试用例
if __name__ == "__main__":
    mock_payload = json.dumps({"event": "order.created", "payload": {"order_id": "ORD-123"}})
    mock_sig = hmac.new("erp_webhook_secret_2026".encode(), mock_payload.encode(), hashlib.sha256).hexdigest()
    print(process_erp_webhook(mock_payload, mock_sig))