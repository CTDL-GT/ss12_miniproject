"""Phần 2 (AI-1): chương trình menu VoltGo. Chạy: python main.py"""
from tram_sac import TramSac, chuan_hoa_bien_so
from lich_sac import LichSac
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het

MENU = """===== VOLTGO - QUẢN LÝ TRẠM SẠC =====
1. Xe đến trạm
2. Gọi xe vào trụ sạc
3. Xe rời hàng chờ
4. Xem hàng chờ
5. Đặt lịch sạc
6. Huỷ lịch sạc
7. Hoàn tác lịch
8. Làm lại lịch
9. Tính tiền sạc
10. Đo hiệu năng hàng đợi
0. Thoát"""


def noi(ds):
    """Nối list biển số thành chuỗi, rỗng thì "trống"."""
    return ", ".join(ds) if ds else "trống"


def main():
    """Vòng lặp menu: in MENU một lần, sau đó mỗi lượt hỏi "Chọn chức năng (0-10): ",
    làm chức năng tương ứng, in một dòng trống. Thông báo đúng từng chữ như mục 3.2 của tài liệu SRS.
    Không dừng vì lỗi ở bất kỳ thao tác nào."""
    tram = TramSac()
    lich = LichSac()
    print(MENU)

    while True:
        try:
            lua_chon = input("Chọn chức năng (0-10): ").strip()
        except EOFError:
            print("Tạm biệt!")
            print()
            break

        try:
            so = int(lua_chon)
        except ValueError:
            so = -1

        if so == 0:
            print("Tạm biệt!")
            print()
            break
        elif so == 1:
            bien_so = input("Biển số: ")
            pin = input("Phần trăm pin: ")
            try:
                loai_hang, bs = tram.xe_den(bien_so, pin)
                ten_hang = "hàng ưu tiên" if loai_hang == "uu_tien" else "hàng thường"
                print(f"Đã xếp {bs} vào {ten_hang}.")
            except ValueError as loi:
                print(f"Lỗi: {loi}")
        elif so == 2:
            bs = tram.goi_xe()
            if bs is None:
                print("Không có xe đang chờ.")
            else:
                print(f"Mời xe {bs} vào trụ sạc.")
        elif so == 3:
            bien_so = input("Biển số: ")
            try:
                bs = chuan_hoa_bien_so(bien_so)
                if tram.roi_hang(bs):
                    print(f"Xe {bs} đã rời hàng chờ.")
                else:
                    print("Lỗi: Không tìm thấy xe trong hàng chờ")
            except ValueError as loi:
                print(f"Lỗi: {loi}")
        elif so == 4:
            uu_tien, thuong = tram.so_xe_cho()
            print(f"Ưu tiên ({uu_tien}): {noi(tram.hang_uu_tien.to_list())}")
            print(f"Thường ({thuong}): {noi(tram.hang_thuong.to_list())}")
            print(f"Vừa gọi: {noi(list(tram.gan_day))}")
        elif so == 5:
            try:
                bs = chuan_hoa_bien_so(input("Biển số: "))
                lich.dat_lich(bs)
                print(f"Đã đặt lịch cho {bs}.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")
            except ValueError as loi:
                print(f"Lỗi: {loi}")
        elif so == 6:
            try:
                bs = chuan_hoa_bien_so(input("Biển số: "))
                if lich.huy_lich(bs):
                    print(f"Đã huỷ lịch của {bs}.")
                else:
                    print("Lỗi: Không có lịch của xe này")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")
            except ValueError as loi:
                print(f"Lỗi: {loi}")
        elif so == 7:
            bs = lich.hoan_tac()
            if bs is None:
                print("Không có thao tác để hoàn tác.")
            else:
                print(f"Đã hoàn tác thao tác của {bs}.")
            print(f"Lịch sạc: {noi(lich.ds_lich)}")
        elif so == 8:
            bs = lich.lam_lai()
            if bs is None:
                print("Không có thao tác để làm lại.")
            else:
                print(f"Đã làm lại thao tác của {bs}.")
            print(f"Lịch sạc: {noi(lich.ds_lich)}")
        elif so == 9:
            kwh_text = input("Số kWh: ")
            try:
                kwh = int(kwh_text)
                if kwh < 1 or kwh > 200:
                    raise ValueError
                print(f"Tiền sạc {kwh} kWh: {dinh_dang_tien(tien_sac(kwh))}")
            except ValueError:
                print("Lỗi: Số kWh phải là số nguyên từ 1 đến 200")
        elif so == 10:
            print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
            for dong in do_goi_het([20000, 40000, 80000]):
                n, ms_list, ms_linked, ms_deque = dong
                print(f"{n} | {ms_list} | {ms_linked} | {ms_deque}")
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")
        print()


if __name__ == "__main__":
    main()
