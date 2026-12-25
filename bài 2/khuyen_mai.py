"""Bảng giá khuyến mãi cuối tuần của Co.opmart: xếp giá tăng dần bằng Merge sort tự viết trên list mới."""


def make_items():
    """Có sẵn. Dữ liệu mẫu: list các cặp (tên sản phẩm, giá khuyến mãi đồng) theo thứ tự ngành hàng gửi lên."""
    return [("Sữa tươi 1L", 32000), ("Gạo ST25 5kg", 165000), ("Nước mắm 500ml", 39000),
            ("Dầu ăn 1L", 52000), ("Mì gói thùng", 105000), ("Bánh quy", 39000)]


def check_price(text):
    """Giá là số nguyên từ 1000 đến 5000000; sai thì ValueError."""
    # Chỉ nhận chuỗi gồm chữ số ASCII (loại bỏ số thập phân, số âm, ký tự lạ, dấu gạch dưới).
    raw_text = text.strip() if isinstance(text, str) else ""
    if not raw_text or not raw_text.isascii() or not raw_text.isdigit():
        raise ValueError("Giá phải là số nguyên từ 1000 đến 5000000")
    price = int(raw_text)
    if price < 1000 or price > 5000000:
        raise ValueError("Giá phải là số nguyên từ 1000 đến 5000000")
    return price


def find_index(items, name):
    """Vị trí sản phẩm có tên name (không phân biệt hoa thường, bỏ khoảng trắng hai đầu); không có thì -1."""
    target = name.strip().casefold()
    for index, (item_name, _price) in enumerate(items):
        if item_name.strip().casefold() == target:
            return index
    return -1


def add_item(items, name, price_text):
    """Thêm sản phẩm vào cuối; trả tên đã bỏ khoảng trắng."""
    cleaned_name = name.strip()
    if not cleaned_name:
        raise ValueError("Tên sản phẩm không được để trống")
    if find_index(items, cleaned_name) != -1:
        raise ValueError(f"Sản phẩm đã có: {cleaned_name}")
    # Kiểm tra giá trước khi thêm để lỗi giá không làm thay đổi bảng gốc.
    price = check_price(price_text)
    items.append((cleaned_name, price))
    return cleaned_name


def update_price(items, name, price_text):
    """Đổi giá sản phẩm đã có; trả (tên, giá cũ, giá mới)."""
    cleaned_name = name.strip()
    if not cleaned_name:
        raise ValueError("Tên sản phẩm không được để trống")
    index = find_index(items, cleaned_name)
    if index == -1:
        raise ValueError(f"Không có sản phẩm {cleaned_name}")
    new_price = check_price(price_text)
    old_name, old_price = items[index]
    items[index] = (old_name, new_price)
    return (old_name, old_price, new_price)


def comes_first(x, y):
    """True nếu x đứng trước hoặc ngang y: giá nhỏ hơn, cùng giá thì tên nhỏ hơn hoặc bằng."""
    if x[1] != y[1]:
        return x[1] < y[1]
    return x[0] <= y[0]


def merge_sort_items(items):
    """List MỚI xếp giá tăng dần, cùng giá theo tên; Merge sort tự viết (cắt tại len // 2); không sửa items."""
    # Cơ sở len <= 1: luôn trả bản sao list mới (items[:]) để list 0 hoặc 1 phần tử không chung tham chiếu đầu vào.
    if len(items) <= 1:
        return items[:]
    mid = len(items) // 2
    left = merge_sort_items(items[:mid])
    right = merge_sort_items(items[mid:])

    # Trộn hai nửa đã xếp vào một list mới; dùng comes_first để ưu tiên bên trái khi ngang nhau (ổn định).
    result = []
    left_index = 0
    right_index = 0
    left_len = len(left)
    right_len = len(right)
    while left_index < left_len and right_index < right_len:
        if comes_first(left[left_index], right[right_index]):
            result.append(left[left_index])
            left_index += 1
        else:
            result.append(right[right_index])
            right_index += 1
    if left_index < left_len:
        result.extend(left[left_index:])
    if right_index < right_len:
        result.extend(right[right_index:])
    return result


def cheapest(items, k_text):
    """k sản phẩm rẻ nhất (k từ 1 đến số sản phẩm), theo thứ tự tăng dần."""
    total = len(items)
    raw_text = k_text.strip() if isinstance(k_text, str) else ""
    if not raw_text or not raw_text.isascii() or not raw_text.isdigit():
        raise ValueError(f"Số sản phẩm phải từ 1 đến {total}")
    count = int(raw_text)
    if count < 1 or count > total:
        raise ValueError(f"Số sản phẩm phải từ 1 đến {total}")
    ranked = merge_sort_items(items)
    return ranked[:count]
