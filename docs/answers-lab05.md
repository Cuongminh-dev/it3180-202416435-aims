# Lab 05 - Hotfix Flow và bảo trì nhiều phiên bản

## Câu 1. Ưu, nhược điểm của Upstream First so với Release First?

### Upstream First

Lỗi được sửa trên nhánh phát triển chính (master)
trước, sau đó bản sửa được lan truyền về các nhánh
release bị ảnh hưởng.

Ưu điểm:

- Đảm bảo nhánh phát triển chính luôn được cập nhật.
- Giảm nguy cơ lỗi xuất hiện trở lại trong phiên bản mới.
- Thuận tiện khi quản lý nhiều phiên bản.

Nhược điểm:

- Có thể mất thêm thời gian để phát hành bản vá khẩn cấp.
- Bản sửa trên master có thể phụ thuộc vào những chức năng
  chưa tồn tại trên phiên bản cũ.
- Có thể xảy ra xung đột khi cherry-pick.

### Release First

Lỗi được sửa trực tiếp trên nhánh hotfix tạo từ
phiên bản bị ảnh hưởng, sau đó lan truyền bản sửa
sang master và các nhánh release liên quan.

Ưu điểm:

- Khắc phục nhanh lỗi trên phiên bản đang sử dụng.
- Hạn chế đưa tính năng mới vào phiên bản cần bảo trì.
- Thuận tiện cho việc phát hành bản vá PATCH.

Nhược điểm:

- Có nguy cơ quên lan truyền bản sửa sang nhánh khác.
- Cần kiểm soát và kiểm toán nhiều phiên bản.
- Có thể phát sinh xung đột khi cherry-pick.

### Áp dụng trong dự án AIMS-mini

Trong Lab 05, dự án sử dụng Release First để sửa
lỗi tìm kiếm DVD phân biệt chữ hoa và chữ thường.

Bản sửa được thực hiện trên nhánh hotfix tạo từ
release/lab04 và phát hành phiên bản v1.0.1.

Sau đó sử dụng git cherry-pick -x để lan truyền
commit sửa lỗi sang master và release/lab05.

## Câu 2. Nếu quên lan truyền bản sửa lỗi sang
release/lab05 thì lệnh nào ở phần F sẽ phát hiện?

Có thể sử dụng lệnh kiểm tra lịch sử cherry-pick:

    git log --all --oneline --grep="cherry picked from commit 399f128"

Trong trường hợp thực hành này, kết quả mong đợi
là hai commit cherry-pick:

- abe4e2a: lan truyền bản sửa sang master.
- f122b61: lan truyền bản sửa sang release/lab05.

Nếu chỉ có một commit thì cần kiểm tra lại quá trình
lan truyền bản sửa lỗi.

Ngoài ra, có thể kiểm tra trực tiếp hành vi của
chương trình trên từng phiên bản bằng từ khóa "lion"
và DVD có tiêu đề "The Lion King".

| Phiên bản | Kết quả mong đợi | Kết quả thực tế |
|---|---|---|
| v1.0.1 | 1 | 1 |
| v1.1.0 | 1 | 1 |
| master | 1 | 1 |

Nếu quên lan truyền bản sửa sang release/lab05,
phiên bản v1.1.0 sẽ trả về 0 thay vì 1.

Việc kiểm tra hành vi giúp xác nhận bản sửa lỗi
hoạt động chính xác trên từng phiên bản, kể cả
khi quá trình cherry-pick có xử lý xung đột.