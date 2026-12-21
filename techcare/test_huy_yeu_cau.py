"""Câu 7: Kiểm thử phương thức huy_yeu_cau với pytest."""
from hang_doi import LinkedQueue


def test_huy_yeu_cau_cuoi_hang():
    # PHA_2 (Câu 7a: xoá dòng assert False và viết kiểm thử)
    q = LinkedQueue()
    q.enqueue("TC001")
    q.enqueue("TC002")
    q.enqueue("TC003")

    assert q.huy_yeu_cau("TC003") is True
    assert q.to_list() == ["TC001", "TC002"]
    assert q.size() == 2
    assert q.tail is not None and q.tail.value == "TC002"

    q.enqueue("TC004")
    assert q.to_list() == ["TC001", "TC002", "TC004"]
    assert q.size() == 3


def test_huy_yeu_cau_dau_hang():
    # PHA_2 (Câu 7b: xoá dòng assert False và viết kiểm thử)
    q = LinkedQueue()
    q.enqueue("TC001")
    q.enqueue("TC002")
    q.enqueue("TC003")

    assert q.huy_yeu_cau("TC001") is True
    assert q.to_list() == ["TC002", "TC003"]
    assert q.size() == 2
    assert q.head is not None and q.head.value == "TC002"
    assert q.dequeue() == "TC002"
