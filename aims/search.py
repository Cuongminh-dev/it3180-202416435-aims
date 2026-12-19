def search_by_category(dvds, category):
    """Tìm kiếm DVD theo thể loại."""
    return [
        dvd for dvd in dvds
        if dvd.category.lower() == category.lower()
    ]


def search_by_title(dvds, keyword):
    """Tìm kiếm DVD theo tên không phân biệt hoa thường."""
    return [
        dvd for dvd in dvds
        if keyword.lower() in dvd.title.lower()
    ]