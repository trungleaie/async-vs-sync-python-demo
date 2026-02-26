import time

def task(name, duration):
    print(f"Bắt đầu {name}...")
    time.sleep(duration)
    print(f"{name} hoàn thành sau {duration}s")

def main():
    start = time.perf_counter()
    task("A", 2)
    task("B", 3)
    end = time.perf_counter()
    print(f"Tổng thời gian: {end - start:.2f}s") # Kết quả ~ 5s


if __name__ == "__main__":
    main()

# Output:
# Bắt đầu A...
# A hoàn thành sau 2s
# Bắt đầu B...
# B hoàn thành sau 3s
# Tổng thời gian: 5.00s
