import asyncio
import httpx
from bs4 import BeautifulSoup
import time

class StaticAsyncScraper:
    def __init__(self, base_url):
        self.base_url = base_url
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
        }

    async def fetch_page(self, client, page_num):
        url = f"{self.base_url}/posts?page={page_num}"
        try:
            response = await client.get(url, timeout=10.0)
            if response.status_code == 200:
                return self.parse_html(response.text)
            return []
        except Exception as e:
            print(f"Error fetching page {page_num}: {e}")
            return []

    def parse_html(self, html):
        soup = BeautifulSoup(html, "lxml")
        articles = []
        # 针对典型静态结构进行解析
        for item in soup.select(".post-card"):
            articles.append({
                "title": item.select_one(".post-title").get_text(strip=True),
                "link": item.select_one("a")["href"],
                "date": item.select_one(".date").get_text(strip=True)
            })
        return articles

    async def run(self, total_pages):
        # 使用限制信号量防止被封 IP
        sem = asyncio.Semaphore(5) 
        async with httpx.AsyncClient(headers=self.headers) as client:
            tasks = []
            for i in range(1, total_pages + 1):
                async def sem_task(p):
                    async with sem:
                        return await self.fetch_page(client, p)
                tasks.append(sem_task(i))
            
            results = await asyncio.gather(*tasks)
            flat_list = [item for sublist in results for item in sublist]
            return flat_list

if __name__ == "__main__":
    scraper = StaticAsyncScraper("https://example-blog.com")
    start_time = time.perf_counter()
    data = asyncio.run(scraper.run(10))
    print(f"Extracted {len(data)} posts in {time.perf_counter() - start_time:.2f}s")