# Changelog

Tất cả những thay đổi đáng chú ý của dự án AIMS-mini
được ghi lại trong tài liệu này.

Định dạng dựa trên Keep a Changelog.
Dự án sử dụng Semantic Versioning.

## [Unreleased]

## [1.0.1] - 2026-12-19

### Added

- Bổ sung phương thức Cart.print_cart() để hiển thị
  danh sách DVD và tổng tiền trong giỏ hàng (#4).
- Bổ sung hàm search_by_title() để tìm kiếm DVD
  theo tên (#5).
- Bổ sung sơ đồ Use Case cho hệ thống AIMS-mini (#6).
- Bổ sung phương thức Cart.total_cost_with_discount()
  để tính tổng tiền sau khi giảm giá.
- Bổ sung các Unit Test kiểm tra giới hạn giỏ hàng
  và chức năng giảm giá.
- Bổ sung thông tin phiên bản của chương trình.

### Changed

- Việt hóa thông báo thêm DVD vào giỏ hàng (#12).
- Cập nhật chương trình main.py để hiển thị
  thông tin giỏ hàng và phiên bản chương trình.

### Fixed

- Sửa lỗi tìm kiếm DVD theo tên có phân biệt
  chữ hoa và chữ thường (#21).
- Chuẩn hóa từ khóa và tiêu đề DVD trước khi tìm kiếm.
- Bổ sung Unit Test kiểm tra chức năng tìm kiếm
  không phân biệt chữ hoa và chữ thường.

### Removed

- Loại bỏ tên DVD khỏi thông báo thêm sản phẩm,
  giữ lại thông báo bằng tiếng Việt (#14).