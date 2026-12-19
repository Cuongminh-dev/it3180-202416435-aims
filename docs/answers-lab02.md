# Lab 02 - Câu hỏi thảo luận

## Câu 1. Vì sao phải đồng bộ master trước khi tạo Pull Request?

Trong quá trình phát triển song song, các thành viên khác
có thể đã tích hợp những thay đổi mới vào nhánh master.

Việc đồng bộ với master trước khi tạo Pull Request giúp:

- Phát hiện và giải quyết xung đột sớm.
- Kiểm tra khả năng tương thích với mã nguồn mới nhất.
- Hạn chế lỗi phát sinh khi tích hợp.
- Giúp quá trình review và merge thuận lợi hơn.

Trong bài thực hành, nhánh feature/search-by-title được tạo
trước khi chức năng print_cart được tích hợp vào master.
Dev 2 đã sử dụng git fetch origin và git merge origin/master
để cập nhật mã nguồn trước khi gửi Pull Request.

## Câu 2. Khi nào không được rebase?

Theo quy ước của học phần, không thực hiện rebase để viết
lại lịch sử của các commit đã được push và chia sẻ với
những thành viên khác.

Rebase tạo ra các commit có mã định danh mới. Nếu thực hiện
trên lịch sử đã được chia sẻ, các thành viên đang sử dụng
lịch sử cũ có thể gặp khó khăn khi đồng bộ và tích hợp
mã nguồn.

Trong quá trình phát triển, chỉ nên sử dụng rebase để
sắp xếp lại các commit cục bộ chưa được chia sẻ hoặc
thực hiện theo quy trình tích hợp đã thống nhất của nhóm.

## Câu 3. Nhánh feature/* khác topic/* như thế nào?

Nhánh feature/* được sử dụng để phát triển một chức năng
mới của phần mềm.

Ví dụ:

- feature/cart-print: Phát triển chức năng in giỏ hàng.
- feature/search-by-title: Phát triển chức năng tìm kiếm DVD.

Nhánh topic/* được sử dụng cho một chủ đề hoặc công việc
cụ thể, chẳng hạn như cập nhật tài liệu, cấu hình hoặc
quy trình phát triển.

Ví dụ:

- topic/pr-template: Tạo mẫu Pull Request.
- topic/use-case-diagram: Bổ sung sơ đồ Use Case.

Cả hai loại nhánh đều giúp cô lập các thay đổi trong quá
trình thực hiện và được tích hợp vào master thông qua
Pull Request theo quy trình của học phần.