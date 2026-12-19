# Lab 04 - Release flow và phiên bản phát hành

## Câu 1. Vì sao release/* không merge vào master?

Trong quy trình Release Flow của dự án, nhánh release/*
được tạo từ master tại thời điểm phát hành để lưu giữ
và bảo trì một phiên bản cụ thể.

Các chức năng mới tiếp tục được phát triển trên master.

Việc không merge toàn bộ nhánh release/* trở lại master
giúp:

- Tránh đưa các thay đổi riêng của phiên bản cũ vào master.
- Giữ lịch sử phát triển rõ ràng.
- Hạn chế xung đột giữa các phiên bản.
- Đảm bảo khả năng bảo trì độc lập từng phiên bản.

Khi có lỗi cần sửa trên nhiều phiên bản, nhóm phát triển
có thể áp dụng bản sửa lỗi phù hợp cho từng nhánh thông
qua Pull Request hoặc cherry-pick.

Ví dụ trong dự án AIMS-mini, nhánh release/lab04 giữ
phiên bản 1.0.0, trong khi master tiếp tục được bổ sung
hai chức năng sort_by_title() và sort_by_cost().

## Câu 2. So sánh Release Flow với GitFlow

| Tiêu chí | Release Flow trong bài thực hành | GitFlow |
|---|---|---|
| Nhánh phát triển chính | master | develop |
| Nhánh phát hành | release/* | release/* |
| Nơi tạo nhánh release | master | develop |
| Vai trò của master | Tích hợp các thay đổi mới | Lưu lịch sử phát hành chính thức |
| Sau khi phát hành | Giữ release để bảo trì | Merge release vào master và develop |
| Độ phức tạp | Đơn giản hơn | Nhiều nhánh và quy tắc hơn |

Release Flow phù hợp với nhóm nhỏ, cần quy trình
phát triển đơn giản và bảo trì nhiều phiên bản.

GitFlow phù hợp với các dự án có chu kỳ phát hành
rõ ràng và cần phân tách giai đoạn phát triển
với giai đoạn chuẩn bị phát hành.

## Câu 3. Vì sao lên phiên bản 1.0.0 mà không phải 0.4.0?

Theo quy tắc Semantic Versioning, số phiên bản có
cấu trúc MAJOR.MINOR.PATCH.

- MAJOR: Thay đổi không tương thích ngược.
- MINOR: Bổ sung chức năng tương thích ngược.
- PATCH: Sửa lỗi tương thích ngược.

Các phiên bản 0.y.z thể hiện sản phẩm đang trong
giai đoạn phát triển ban đầu, giao diện công khai
chưa được coi là ổn định.

Trong dự án AIMS-mini:

- v0.1.0: Khởi tạo các chức năng cơ bản.
- v0.2.0: Bổ sung hiển thị giỏ hàng và tìm kiếm DVD.
- v0.3.0: Bổ sung giảm giá, sửa lỗi và kiểm thử.
- v1.0.0: Đánh dấu phiên bản phát hành chính thức đầu tiên.

Việc lựa chọn phiên bản 1.0.0 thể hiện dự án xác định
giao diện công khai ổn định và bắt đầu cam kết về
khả năng tương thích của các phiên bản tiếp theo.

Nếu tiếp tục sử dụng 0.4.0, dự án vẫn được xem là
đang trong giai đoạn phát triển ban đầu.