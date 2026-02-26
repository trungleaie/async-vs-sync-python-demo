import asyncio
import time

async def task(name, duration):
    print(f"Bắt đầu {name}...")
    await asyncio.sleep(duration) # Giả lập chờ I/O
    print(f"{name} hoàn thành sau {duration}s")

async def main():
    start = time.perf_counter()
    # Chạy đồng thời cả hai tác vụ
    await asyncio.gather(
        task("A", 2),
        task("B", 3)
    )
    end = time.perf_counter()
    print(f"Tổng thời gian: {end - start:.2f}s") # Kết quả ~ 3s

if __name__ == "__main__":
    asyncio.run(main())

# Output:
# Bắt đầu A...
# Bắt đầu B...
# A hoàn thành sau 2s
# B hoàn thành sau 3s
# Tổng thời gian: 3.00s
