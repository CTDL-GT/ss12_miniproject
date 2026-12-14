"""Kiểm thử biên cho LinkedQueue, LinkedStack và LichSac."""
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def test_queue_rong_va_lay_het_roi_them_lai():
    q = LinkedQueue()
    assert q.is_empty()
    assert q.size() == 0
    try:
        q.dequeue()
        assert False, "dequeue hàng rỗng phải báo lỗi"
    except IndexError as loi:
        assert str(loi) == "hàng đợi rỗng"
    q.enqueue("A")
    assert q.peek() == "A"
    assert q.dequeue() == "A"
    assert q.head is None and q.tail is None
    q.enqueue("B")
    assert q.to_list() == ["B"]
    assert q.dequeue() == "B"


def test_queue_roi_hang_dau_giua_cuoi_va_khong_co():
    q = LinkedQueue()
    for gia_tri in ("A", "B", "C", "D"):
        q.enqueue(gia_tri)
    assert q.roi_hang("A") is True
    assert q.roi_hang("C") is True
    assert q.roi_hang("D") is True
    assert q.to_list() == ["B"]
    assert q.head is q.tail
    assert q.roi_hang("X") is False
    assert q.roi_hang("B") is True
    assert q.head is None and q.tail is None and q.size() == 0


def test_queue_xoa_gia_tri_trung_lap_chi_xoa_node_dau():
    q = LinkedQueue()
    for gia_tri in (1, 2, 1):
        q.enqueue(gia_tri)
    assert q.roi_hang(1) is True
    assert q.to_list() == [2, 1]
    assert q.tail.value == 1
    assert q.size() == 2


def test_stack_rong_mot_phan_tu_va_clear():
    s = LinkedStack()
    for thao_tac in (s.pop, s.peek):
        try:
            thao_tac()
            assert False, "thao tác trên ngăn xếp rỗng phải báo lỗi"
        except IndexError as loi:
            assert str(loi) == "ngăn xếp rỗng"
    s.push("A")
    assert s.peek() == "A" and s.size() == 1
    assert s.pop() == "A"
    s.push("B")
    s.push("C")
    s.clear()
    assert s.is_empty() and s.size() == 0 and s.head is None


def test_lich_dat_trung_va_huy_o_dau_giua_cuoi():
    lich = LichSac()
    for bs in ("A", "B", "C"):
        lich.dat_lich(bs)
    try:
        lich.dat_lich("B")
        assert False, "lịch trùng phải báo lỗi"
    except ValueError as loi:
        assert str(loi) == "Xe đã có lịch sạc"
    assert lich.huy_lich("B") is True
    assert lich.ds_lich == ["A", "C"]
    assert lich.huy_lich("A") is True
    assert lich.huy_lich("C") is True
    assert lich.ds_lich == []
    assert lich.huy_lich("X") is False


def test_lich_hoan_tac_lam_lai_dat_lich():
    lich = LichSac()
    lich.dat_lich("A")
    assert lich.hoan_tac() == "A"
    assert lich.ds_lich == []
    assert lich.lam_lai() == "A"
    assert lich.ds_lich == ["A"]


def test_lich_hoan_tac_lam_lai_huy_giu_dung_vi_tri():
    lich = LichSac()
    for bs in ("A", "B", "C"):
        lich.dat_lich(bs)
    assert lich.huy_lich("B") is True
    assert lich.ds_lich == ["A", "C"]
    assert lich.hoan_tac() == "B"
    assert lich.ds_lich == ["A", "B", "C"]
    assert lich.lam_lai() == "B"
    assert lich.ds_lich == ["A", "C"]


def test_thao_tac_moi_sau_hoan_tac_xoa_lich_lam_lai():
    lich = LichSac()
    lich.dat_lich("A")
    assert lich.hoan_tac() == "A"
    lich.dat_lich("B")
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["B"]
