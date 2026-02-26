# ⚡ Python Concurrency: Sync vs. Async with `asyncio`

Góc nhìn tổng quan, ví dụ thực tế và các lưu ý quan trọng khi triển khai lập trình bất đồng bộ (Asynchronous Programming) trong Python.

---

## 📌 Tổng quan

Trong lập trình truyền thống (**Synchronous**), các tác vụ được thực thi tuần tự. Nếu một tác vụ tốn thời gian (như gọi API hoặc truy vấn cơ sở dữ liệu), CPU sẽ ở trạng thái nhàn rỗi (idle) để chờ phản hồi, gây lãng phí tài nguyên.

`asyncio` là framework của Python giúp xử lý **concurrency** (tính đồng thời), cho phép tạm dừng một tác vụ đang chờ và bắt đầu ngay một tác vụ khác để tối ưu hóa hiệu suất.

> **Visual Concept:**
> ![Sync vs Async](sync_async_asyncio.svg) 

---

## 🛠 Cách thức hoạt động

### 1. Các khái niệm cốt lõi

* **`async def`**: Định nghĩa một hàm là một **coroutine**. Đây là một hàm đặc biệt có thể tạm dừng và tiếp tục lại.
* **`await`**: Chỉ được dùng bên trong hàm `async`. Nó ra lệnh cho Python: *"Tôi chuẩn bị chờ kết quả này, hãy trả lại quyền kiểm soát cho Event Loop để chạy các tác vụ khác."*
* **Event Loop**: Đóng vai trò là bộ điều phối (scheduler), quản lý tất cả các coroutines, quyết định tác vụ nào chạy, tác vụ nào tạm dừng.

### 2. Demo Code: Sync vs. Async

#### 🔴 Cách tiếp cận Đồng bộ (Synchronous)
Tác vụ sau phải chờ tác vụ trước kết thúc hoàn toàn.
```python
sync_demo.py
```

#### 🟢 Cách tiếp cận Bất đồng bộ (Asynchronous)
Sử dụng asyncio.gather() để chạy song song các coroutines.
```python
async_demo.py
```

**⚠️ Những hiểu lầm thường gặp**

Async giúp code nhanh hơn khi bạn đang CHỜ, không phải khi bạn đang TÍNH TOÁN.

**Khi nào nên dùng `asyncio`? (I/O-Bound)**

Phát huy tối đa hiệu quả khi chương trình dành phần lớn thời gian chờ thiết bị ngoại vi hoặc mạng:

- **Network Requests**: Gọi nhiều API cùng lúc (sử dụng `httpx` hoặc `aiohttp`).

- **Database Queries**: Chạy nhiều truy vấn độc lập.

- **Message Queues**: Chờ tin nhắn mới từ queue.

**Khi nào KHÔNG nên dùng? (CPU-Bound)**
Nếu tác vụ tiêu tốn CPU (tính toán ma trận, xử lý ảnh, sắp xếp dữ liệu lớn), `asyncio` sẽ không giúp ích vì CPU đang làm việc liên tục, không có thời gian nhàn rỗi để "chờ".

**Giải pháp**: Sử dụng `multiprocessing` để tận dụng nhiều lõi CPU (hoặc tính năng disable GIL trong Python 3.14+).

## ⚖️ So sánh nhanh: Concurrency vs. Parallelism

| Đặc điểm | `asyncio` (Concurrency) | `multiprocessing` (Parallelism) |
| --- | --- | --- |
| **Cơ chế** | Chạy xen kẽ các tác vụ trên 1 lõi CPU | Chạy song song thực sự trên nhiều lõi CPU |
| **Quản lý** | Event Loop & GIL | Tách biệt các Process |
| **Phù hợp nhất** | I/O-bound (Web, API, Database) | CPU-bound (Data Science, Image Processing) |

## 💡 Kết luận
Bất cứ khi nào CPU của bạn đang ở trạng thái rảnh rỗi do phải chờ một nguồn lực bên ngoài, hãy giao việc cho nó bằng `async`. Đây là chìa khóa để viết các hệ thống Python hiệu năng cao và có khả năng mở rộng tốt.