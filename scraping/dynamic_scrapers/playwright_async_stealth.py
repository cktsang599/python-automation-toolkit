import asyncio
import random
from playwright.async_api import async_playwright

class DynamicScraper:
    def __init__(self):
        self.user_agents = [
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36"
        ]

    async def fetch_dynamic_content(self, url: str):
        async with async_playwright() as p:
            # 模拟真实的浏览器启动参数
            browser = await p.chromium.launch(headless=True)
            context = await browser.new_context(
                user_agent=random.choice(self.user_agents),
                viewport={'width': 1920, 'height': 1080}
            )
            
            page = await context.new_page()
            
            try:
                print(f"[!] Navigating to: {url}")
                # 模拟人类行为：设置等待超时和达到网络空闲状态
                await page.goto(url, wait_until="networkidle", timeout=60000)
                
                # 模拟滚动以触发懒加载内容
                for _ in range(3):
                    await page.mouse.wheel(0, 500)
                    await asyncio.sleep(random.uniform(1, 2))

                # 提取目标数据（以通用的标题和价格为例）
                products = await page.query_selector_all('.product-item') # 根据目标修改选择器
                results = []
                
                for item in products:
                    title = await item.inner_text('.title')
                    price = await item.inner_text('.price')
                    results.append({
                        "title": title.strip(),
                        "price": price.strip(),
                        "timestamp": "2026-05-12"
                    })
                
                return results

            except Exception as e:
                print(f"[X] Error during scraping: {e}")
                return []
            finally:
                await browser.close()

async def main():
    scraper = DynamicScraper()
    data = await scraper.fetch_dynamic_content("https://example-dynamic-site.com")
    print(f"[*] Extracted {len(data)} items.")

if __name__ == "__main__":
    asyncio.run(main())