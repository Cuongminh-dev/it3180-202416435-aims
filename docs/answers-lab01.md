# Lab 01 - Câu hỏi thảo luận

## Câu 1. Cấu hình --global được lưu ở đâu? Khác gì so với --local?

Cấu hình --global thường được lưu trong file ~/.gitconfig,
áp dụng mặc định cho các repository của người dùng hiện tại.

Cấu hình --local được lưu trong file .git/config của từng
repository và chỉ có hiệu lực trong repository đó.

Khi cùng một thuộc tính được thiết lập ở cả hai phạm vi,
Git ưu tiên cấu hình --local.

## Câu 2. Vì sao sử dụng git mv?

Lệnh git mv giúp di chuyển hoặc đổi tên file đã được Git
theo dõi, đồng thời đưa thay đổi vào Staging Area.

Sử dụng git mv giúp giảm số lượng thao tác thủ công và
hạn chế bỏ sót thay đổi khi tổ chức lại mã nguồn.

Trong bài thực hành, sau khi di chuyển cart.py vào thư mục
aims, có thể truy vết lịch sử của file bằng lệnh:

`git log --oneline --follow -- aims/cart.py`

## Câu 3. release/lab01 có phải là baseline không?

Có. Trong phạm vi bài thực hành, release/lab01 được sử dụng
để xác định phiên bản đã hoàn thành và được lựa chọn để nộp.

Phiên bản này là cơ sở để đối chiếu, kiểm tra và đánh giá
kết quả thực hiện Lab 01.

Các thay đổi tiếp theo trên nhánh master không tự động
làm thay đổi release/lab01. Việc sửa đổi phiên bản đã nộp
cần được kiểm soát theo quy trình của học phần.

## Câu 4. Vì sao không commit trực tiếp lên master
dù làm việc một mình?

Sử dụng nhánh riêng giúp cô lập các thay đổi đang thực hiện,
hạn chế ảnh hưởng đến phiên bản ổn định trên master.

Thông qua Pull Request, người thực hiện có thể kiểm tra
lại mã nguồn, mô tả mục đích thay đổi và ghi nhận kết quả
kiểm thử trước khi tích hợp.

Quy trình này giúp quản lý lịch sử thay đổi rõ ràng và
hình thành thói quen làm việc nhóm trong phát triển phần mềm.