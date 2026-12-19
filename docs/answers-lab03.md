# Lab 03 - Câu hỏi thảo luận

## Câu 1. Merge base là gì?

Merge base là commit tổ tiên chung tốt nhất của hai commit
hoặc hai nhánh đang được xem xét hợp nhất.

Git sử dụng merge base làm cơ sở để xác định những thay đổi
đã xảy ra trên từng nhánh và thực hiện quá trình hợp nhất.

Ví dụ trong bài thực hành, hai nhánh feature/vietnamese-messages
và feature/show-added-title được tạo từ cùng một phiên bản
của master.

Khi cả hai nhánh cùng chỉnh sửa một dòng thông báo trong
phương thức add_dvd(), Git không thể tự động quyết định
nội dung cần giữ lại và phát sinh xung đột.

Người phát triển cần kiểm tra và kết hợp thay đổi của cả
hai nhánh để bảo đảm yêu cầu chức năng.

Có thể sử dụng lệnh sau để xác định merge base:

`git merge-base <branch1> <branch2>`

## Câu 2. Vì sao master và release/* phải dùng revert?

Các nhánh master và release/* chứa lịch sử thay đổi đã
được chia sẻ với các thành viên trong nhóm hoặc đã được
sử dụng để phát hành sản phẩm.

Việc sử dụng reset hoặc rebase để viết lại lịch sử trên
những nhánh này có thể gây mất đồng bộ giữa các thành viên
và ảnh hưởng đến khả năng truy vết phiên bản.

Git revert tạo một commit mới đảo ngược những thay đổi
của commit cần hoàn tác mà vẫn giữ nguyên lịch sử trước đó.

Việc sử dụng revert mang lại các lợi ích:

- Bảo toàn lịch sử phát triển phần mềm.
- Hạn chế ảnh hưởng đến công việc của các thành viên khác.
- Cho phép truy vết nguyên nhân và quá trình hoàn tác.
- Hỗ trợ kiểm tra và quản lý các phiên bản đã phát hành.

Trong bài thực hành, nhóm thay đổi hiển thị tên DVD trong
thông báo được hoàn tác thông qua nhánh
bugfix/revert-show-added-title và Pull Request #14.

Quá trình này giúp khôi phục thông báo trước đó mà vẫn
giữ lại lịch sử của Pull Request #13.