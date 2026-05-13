import asyncio
import time

class RateLimiter:
    """滑动窗口限流器"""
    def __init__(self, max_calls: int, period: float):
        self.max_calls = max_calls
        self.period = period
        self.calls = []

    async def wait_for_slot(self):
        while True:
            now = time.time()
            # 移除过期的记录
            self.calls = [c for c in self.calls if c > now - self.period]
            
            if len(self.calls) < self.max_calls:
                self.calls.append(now)
                return
            
            # 等待最早的一个槽位释放
            sleep_time = self.calls[0] + self.period - now
            await asyncio.sleep(max(0, sleep_time))

async def fetch_worker(limiter, task_id):
    await limiter.wait_for_slot()
    print(f"Task {task_id} executed at {time.strftime('%H:%M:%S')}")

async def main():
    # 每 5 秒允许 2 次调用
    limiter = RateLimiter(max_calls=2, period=5)
    tasks = [fetch_worker(limiter, i) for i in range(5)]
    await asyncio.gather(*tasks)

if __name__ == "__main__":
    asyncio.run(main())