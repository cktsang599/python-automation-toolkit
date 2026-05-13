import logging
from typing import List, Dict

# 模拟 ERP 接口类
class ERPSystemClient:
    def __init__(self, api_key: str):
        self.api_key = api_key

    def update_product_price(self, sku: str, new_price: float) -> bool:
        # 模拟调用 ERP API
        logging.info(f"ERP: Updating SKU {sku} with price {new_price}")
        return True

def sync_market_data_to_erp(market_data: List[Dict], erp_client: ERPSystemClient):
    """
    业务逻辑：仅当市场价格低于内部指导价且库存充足时更新
    """
    success_count = 0
    for item in market_data:
        sku = item.get("sku")
        market_price = item.get("price")
        
        # 模拟复杂的业务判断逻辑
        if not sku or market_price <= 0:
            logging.warning(f"Invalid data encountered: {item}")
            continue
            
        try:
            # 假设这里有一个内部价格库比对逻辑
            is_updated = erp_client.update_product_price(sku, market_price)
            if is_updated:
                success_count += 1
        except Exception as e:
            logging.error(f"Sync failed for SKU {sku}: {e}")
            
    return success_count

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    test_data = [{"sku": "MAC-PRO-2026", "price": 19999.0}, {"sku": "IPHONE-18", "price": 8999.0}]
    client = ERPSystemClient("mock-secret-key")
    count = sync_market_data_to_erp(test_data, client)
    print(f"Successfully synced {count} items.")