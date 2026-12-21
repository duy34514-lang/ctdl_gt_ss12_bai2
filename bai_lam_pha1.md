# BÀI LÀM PHA 1 – HACKATHON 02 (TECHCARE)

- **Mã đề:** H02
- **Họ tên:**
- **Lớp:**
- **Link repository:**
- **Hệ điều hành (Windows/macOS):** Windows
- **Phiên bản Python (gõ `python --version`):** Python 3.14.5

## Câu 1. Phân tích độ phức tạp thuật toán

| Hàm               | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu)                                                                                          |
| ----------------- | -------------------------------- | -------------------------------------------------------------------------------------------------------- |
| tim_yeu_cau       | O(n)                             | Trường hợp xấu nhất phải duyệt hết `n` phần tử khi mã cần tìm nằm ở cuối hoặc không có trong danh sách.  |
| dem_yeu_cau_trung | O(n^2)                           | Hai vòng lặp lồng nhau duyệt tất cả `n(n-1)/2` cặp phần tử trong danh sách.                              |
| kiem_tra_tat_ca   | O(n)                             | Trường hợp xấu nhất phải duyệt hết `n` phần tử khi tất cả đều `"completed"` hoặc phần tử cuối khác vậy. |

## Câu 2. Cài đặt hàng đợi bằng danh sách liên kết đơn

> Chấm trực tiếp trên file `techcare/hang_doi.py`. Đánh dấu `[x]` vào các mục đã hoàn thành.

- [x] enqueue
- [x] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [x] size

## Câu 3. Quản lý yêu cầu với chức năng Hoàn tác

> Chấm trực tiếp trên file `techcare/quan_ly_yeu_cau.py`.

- [x] them_yeu_cau
- [x] xoa_yeu_cau
- [x] hoan_tac

## Câu 4. Chức năng Làm lại

> Chấm trực tiếp trên file `techcare/quan_ly_yeu_cau.py`.

- [x] hoan_tac đẩy thao tác vào \_lam_lai
- [x] lam_lai
- [x] them_yeu_cau, xoa_yeu_cau xoá hết \_lam_lai khi có thao tác mới

## Câu 5. Bài toán đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file `techcare/de_quy.py`.

- [x] tong_chi_phi
- [x] la_doi_xung (đã sửa trường hợp cơ sở)

### b) Chuỗi gây lỗi

```text
ABBA
```

### b) Tên lỗi Python báo

```text
IndexError: string index out of range
```

### b) Nguyên nhân

Trường hợp cơ sở ban đầu chỉ kiểm tra `len(ma) == 1`. Với chuỗi đối xứng có độ dài chẵn như `"ABBA"` (hoặc chuỗi rỗng `""`), lời gọi đệ quy `ma[1:-1]` thu về chuỗi rỗng `""` (độ dài 0), không khớp điều kiện dừng nên khi truy cập `ma[0] != ma[-1]` sẽ gây lỗi `IndexError`.
