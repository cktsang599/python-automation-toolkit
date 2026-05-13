import asyncio
from playwright.async_api import async_playwright

async def scrape_complex_portal(url: str):
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        
        # 针对 Mac 环境优化的 Headers
        await page.set_extra_http_headers({
            "Accept-Language": "en-US,en;q=0.9",
            "Referer": "https://www.google.com/"
        })

        try:
            await page.goto(url)
            
            # 案例：等待搜索框出现并模拟输入
            search_selector = 'input[name="q"]'
            await page.wait_for_selector(search_selector, state="visible")
            await page.fill(search_selector, "Fintech Automation")
            await page.keyboard.press("Enter")
            
            # 等待结果页加载
            result_container = '.search-results'
            await page.wait_for_selector(result_container, timeout=10000)

            # 获取所有链接
            links = await page.eval_on_selector_all(
                '.result-link', 
                'elements => elements.map(el => el.href)'
            )
            
            print(f"Successfully retrieved {len(links)} links.")
            return links

        except Exception as e:
            import logging
            logging.error(f"Scraping failed: {str(e)}")
            return []
        finally:
            await browser.close()

if __name__ == "__main__":
    target_url = "https://example-search-portal.com"
    asyncio.run(scrape_complex_portal(target_url))