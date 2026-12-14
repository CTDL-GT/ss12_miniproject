# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | Codex | (thêm link chia sẻ cuộc trò chuyện nếu cần nộp) | Hoàn thiện mã, kiểm thử và phân tích trong dự án VoltGo |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | Giữ | `[{'kwh': 3}, {'kwh': 7}]` → `10` | Cộng đúng trong O(n) nếu mọi phiên có trường `kwh` hợp lệ. |
| ai_bo_phien_xong | Thay bằng `bo_phien_xong` | Hai phiên liên tiếp trạng thái `xong`, theo sau bởi phiên `dang_sac`; bản AI có thể để sót phiên `xong` thứ hai và sửa list gốc | Xoá trong lúc lặp làm bỏ qua phần tử sau vị trí vừa xoá; bản sửa tạo list mới trong O(n). |
| ai_dem_luot | Giữ cho danh sách nhỏ | `['A', 'B', 'A']` → `[('A', 2), ('B', 1)]` | Kết quả đúng và đúng thứ tự lần xuất hiện đầu; cách làm O(n²), nên cân nhắc tối ưu nếu dữ liệu lớn. |

## 3. Mã AI viết cho bạn ở Phần 2: lỗi và cách kiểm chứng

Trong `ai_bo_phien_xong`, vòng lặp duyệt list đồng thời gọi `remove`. Với dữ liệu thử `[xong-A, xong-B, dang_sac-C]`, sau khi xoá A, B dịch sang vị trí vừa duyệt; vòng lặp tiếp tục ở chỉ số kế tiếp nên B có thể bị bỏ sót. Hàm còn trả lại chính list đầu vào đã bị sửa. Bản `bo_phien_xong` dùng phép lọc tạo list mới, sau đó kiểm tra rằng kết quả chỉ còn C và list gốc vẫn giữ cả ba phiên.

**Các trường hợp đã chạy:** hàng đợi rỗng, lấy hết rồi thêm lại, xoá node đầu/giữa/cuối, stack rỗng và clear, trùng lịch, hoàn tác/làm lại đặt và huỷ, thao tác mới sau undo, gọi luân phiên sau ba xe ưu tiên, biển số/pin/kWh không hợp lệ.
