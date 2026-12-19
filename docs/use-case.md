# Use Case Diagram - AIMS-mini

## 1. Mô tả hệ thống

AIMS-mini là chương trình hỗ trợ quản lý giỏ hàng DVD,
cho phép thêm, xóa, tìm kiếm và hiển thị thông tin DVD.

## 2. Tác nhân

- Khách hàng (Customer).

## 3. Sơ đồ Use Case

```mermaid
flowchart LR
    A["Khách hàng"]

    subgraph AIMS-mini
        UC1(["Thêm DVD vào giỏ hàng"])
        UC2(["Xóa DVD khỏi giỏ hàng"])
        UC3(["Hiển thị giỏ hàng"])
        UC4(["Tính tổng tiền"])
        UC5(["Tìm kiếm DVD theo tên"])
    end

    A --- UC1
    A --- UC2
    A --- UC3
    A --- UC4
    A --- UC5
```

## 4. Danh sách Use Case

| Mã | Tên Use Case | Phương thức |
|---|---|---|
| UC01 | Thêm DVD | add_dvd() |
| UC02 | Xóa DVD | remove_dvd() |
| UC03 | Hiển thị giỏ hàng | print_cart() |
| UC04 | Tính tổng tiền | total_cost() |
| UC05 | Tìm kiếm DVD | search_by_title() |