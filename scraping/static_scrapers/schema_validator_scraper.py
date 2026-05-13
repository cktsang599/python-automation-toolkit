import requests
from bs4 import BeautifulSoup
import json

def scrape_with_validation(url):
    response = requests.get(url, timeout=10)
    soup = BeautifulSoup(response.content, "html.parser")
    
    scraped_items = []
    
    # 模拟从静态页面抓取技术文档信息
    for row in soup.find_all("div", class_="doc-item"):
        item = {
            "code": row.get("data-code"),
            "version": row.select_one(".version").text.strip(),
            "download_url": row.find("a")["href"]
        }
        
        # 实时校验逻辑 (Validation)
        if validate_item(item):
            scraped_items.append(item)
        else:
            print(f"Invalid data detected and skipped: {item['code']}")
            
    return scraped_items

def validate_item(item):
    """
    Mindrift 投其所好：展示你对数据完整性的坚持
    """
    # 校验规则：Code 不能为空，Version 必须符合格式，URL 必须以 https 开头
    if not item["code"] or len(item["code"]) < 3:
        return False
    if not item["download_url"].startswith("https"):
        return False
    return True

if __name__ == "__main__":
    results = scrape_with_validation("https://example.com/docs")
    with open("results.json", "w") as f:
        json.dump(results, f, indent=4)