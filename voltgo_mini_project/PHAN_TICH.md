# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** (điền tên sinh viên)
- **Lớp:** (điền lớp)
- **Link repository:** (điền sau khi tạo repository)
- **Máy đo:** Windows 11, Intel64 Family 6 Model 183, Python 3.14.5

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | LinkedQueue, hai hàng riêng | enqueue/dequeue O(1); kiểm tra trùng O(n) | FIFO, thêm cuối và lấy đầu nhanh, không dịch chuyển phần tử | List: `pop(0)` O(n); không dùng chung hàng vì cần phân loại ưu tiên |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai LinkedQueue và bộ đếm `_lien_tiep` | goi_xe O(1) | Chọn hàng theo bộ đếm mà vẫn giữ FIFO trong mỗi hàng | Sắp xếp theo pin sẽ tốn thêm thời gian và đổi thứ tự đến |
| Xe rời hàng chờ (FR-07) | Duyệt liên kết đơn của từng hàng | O(n) | Bỏ node cần tìm mà không dựng cấu trúc tra cứu bổ sung | Tìm kiếm tuyến tính qua list rồi dịch phần tử cũng O(n) |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | List lưu thứ tự lịch; hai LinkedStack lưu lịch sử và redo | Đặt/huỷ O(n); undo/redo của đặt O(1), của huỷ O(n) do chèn/xoá trong list | List biểu diễn thứ tự lượt tự nhiên; stack lấy thao tác gần nhất trước | Queue không phù hợp vì cần thao tác mới nhất; linked list làm truy cập vị trí theo lượt phức tạp |
| Danh sách 5 xe vừa gọi (FR-06) | `collections.deque(maxlen=5)` | append O(1), lấy danh sách O(5) | Tự loại xe cũ nhất khi đủ 5 phần tử | List cần xoá đầu hoặc tự giới hạn độ dài |
| Tính tiền theo bậc (FR-08) | Đệ quy trên danh sách các bậc giá | O(b), b là số bậc; độ sâu đệ quy O(b) | Mỗi bước tính phần năng lượng thuộc một bậc rồi xử lý phần còn lại | Vòng lặp bị cấm theo yêu cầu; tra cứu bảng không cần dict |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| LinkedQueue.enqueue | O(1) | Nối node mới qua `tail` và cập nhật kích thước. |
| LinkedQueue.dequeue | O(1) | Lấy `head` rồi chuyển `head` sang node kế tiếp. |
| LinkedQueue.roi_hang | O(n) | Có thể phải duyệt hết hàng để tìm node. |
| LichSac.huy_lich | O(n) | Tìm vị trí rồi xoá phần tử trong list. |
| LichSac.hoan_tac (thao tác huỷ) | O(n) | Khôi phục lịch huỷ bằng cách chèn vào đúng vị trí trong list. |
| TramSac.xe_den | O(n) | Chuẩn hoá và dò cả hai hàng để từ chối biển số trùng. |
| TramSac.goi_xe | O(1) | Chọn một hàng, dequeue một node, cập nhật bộ đếm và deque gần đây. |

## 3. Số đo hiệu năng (chức năng 10 trên máy đo)

Đo một lần mỗi cấu trúc bằng `timeit(number=1)`; thời gian tính bằng mili giây.

```text
n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
20000 | 318.6 | 2.1 | 1.0
40000 | 1258.8 | 3.9 | 1.1
80000 | 3444.5 | 15.0 | 4.2
```

Khi n tăng gấp đôi, `list.pop(0)` tăng khoảng 4 lần ở cặp đo đầu, phù hợp với việc phải dịch chuyển phần tử còn lại mỗi lần lấy. LinkedQueue và deque có độ phức tạp tuyến tính khi lấy hết n phần tử; số đo có nhiễu do mỗi cách chỉ đo một lần, nhất là ở thời gian rất ngắn. Hàng chờ của VoltGo dùng LinkedQueue để mỗi lần gọi xe chỉ mất O(1); deque phù hợp cho danh sách gần đây có giới hạn 5 phần tử.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng với danh sách phiên có trường `kwh` là số; không xử lý thiếu trường | O(n) thời gian, O(1) bộ nhớ phụ | Cộng từng phiên một lần, không sửa dữ liệu đầu vào. |
| ai_bo_phien_xong | Sai | O(n²) trong trường hợp xấu nhất | Xoá phần tử ngay trong lúc duyệt làm dịch list và có thể bỏ qua phiên “xong” liền kề; đồng thời sửa list đầu vào. |
| ai_dem_luot | Đúng về kết quả và thứ tự với đầu vào hợp lệ; chậm khi dữ liệu lớn | O(n²) thời gian | Mỗi biển số dùng membership tuyến tính và `count()` tuyến tính; giữ thứ tự xuất hiện đầu tiên. |

Bản sửa `bo_phien_xong` tạo list mới bằng một lần duyệt, giữ thứ tự và không thay đổi đầu vào, nên chạy O(n).
