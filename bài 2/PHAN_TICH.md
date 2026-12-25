# Phân tích và thiết kế: bảng giá khuyến mãi Co.opmart

Kho nộp bài: `[Tên Lớp]_IT301_Session18_TH02`

## 1. Input / Output

Quy ước chung: `items` là `list[tuple[str, int]]` gồm các cặp `(tên sản phẩm, giá khuyến mãi đồng)`. Tên được bỏ khoảng trắng hai đầu (`strip()`) và so trùng không phân biệt hoa thường (`casefold()`). Giá hợp lệ là chuỗi chữ số ASCII nguyên trong đoạn `[1000, 5000000]`. Các hàm trong `khuyen_mai.py` không gọi `input()` hay `print()`; mọi lỗi nghiệp vụ ném `ValueError` để `main.py` bắt và in `Lỗi: <thông báo>`.

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem bảng giá** | Lựa chọn `"1"` (`str`); dùng bảng hiện tại `items` | Danh sách mới đã xếp tăng dần theo `(giá, tên)`, in dạng `1. <tên> - <giá> đ` ...; bảng gốc giữ nguyên thứ tự gửi (Bẫy 4). Với 6 mẫu: `Bánh quy` (39000) đứng trước `Nước mắm 500ml` (39000) (Bẫy 1) | Không đổi bảng gốc (`items == snapshot`). Nội bộ `merge_sort_items` với 1 phần tử trả list mới (`out is not one`, Bẫy 3); với list rỗng trả `[]`; với 50.000 sản phẩm xếp xong trong ~0,45 s (< 3 s, Bẫy 5) |
| **2. Thêm sản phẩm** | Lựa chọn `"2"` (`str`), `name` (`str`), `price_text` (`str`) | Thêm `(name.strip(), int(price))` vào cuối `items`; in `Đã thêm <tên đã bỏ khoảng trắng>` | Tên rỗng / chỉ khoảng trắng → `Lỗi: Tên sản phẩm không được để trống`. Tên trùng (không phân biệt hoa thường, giữ nguyên dạng gõ đã `strip()`) → `Lỗi: Sản phẩm đã có: <tên>`. Giá sai (`999`, `5000001`, `12.5`, `-2000`, `abc`, `""`, `1_000`, `+2000`) → `Lỗi: Giá phải là số nguyên từ 1000 đến 5000000` (Bẫy 2, bảng gốc không đổi) |
| **3. Đổi giá** | Lựa chọn `"3"` (`str`), `name` (`str`), `price_text` (`str`) | Cập nhật giá tại vị trí tìm thấy, giữ nguyên tên gốc đã lưu; in `Đã đổi giá <tên gốc>: <giá cũ> -> <giá mới>`. Khi trùng giá mới (ví dụ `Gạo ST25 5kg` đổi về `29000`, ngang `Trứng gà 10 quả`), lần xem sau xếp `Gạo ST25 5kg` trước (Bẫy 1) | Tên rỗng → `Lỗi: Tên sản phẩm không được để trống`. Không tìm thấy sản phẩm → `Lỗi: Không có sản phẩm <tên đã strip()>`. Giá sai (như Bẫy 2) → `Lỗi: Giá phải là số nguyên từ 1000 đến 5000000` (giá cũ được giữ nguyên) |
| **4. Xem k sản phẩm rẻ nhất** | Lựa chọn `"4"` (`str`), `k_text` (`str`) | Kiểm tra `k` là số nguyên trong `1..len(items)`; in `k` dòng đầu của list mới đã xếp dạng `<stt>. <tên> - <giá> đ` | `k` là `"0"`, `> n`, `"-1"`, `"x"`, `""`, số thập phân... → `Lỗi: Số sản phẩm phải từ 1 đến <n>` |
| **5. Thoát** | Lựa chọn `"5"` (`str`) | In `Đang có <n> sản phẩm. Tạm biệt!` và thoát vòng lặp | — |
| **Lựa chọn ngoài 1–5** | Chuỗi khác (`"9"`, `""`, `"abc"`, ...) | — | In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và tiếp tục lặp menu |

## 2. Luồng chương trình

**Các bước tổng quát (`main.py`):**

1. Khởi tạo `items = make_items()` gồm 6 sản phẩm mẫu theo thứ tự ngành hàng gửi lên.
2. Lặp vô hạn (`while True`):
   - Gọi `show_menu()` in tiêu đề `CO.OPMART - KHUYẾN MÃI CUỐI TUẦN` và 5 lựa chọn.
   - Đọc `choice = input("Chọn chức năng (1-5): ").strip()`.
   - Nhánh `"1"`: gọi `show_rows(merge_sort_items(items))` — chỉ hiển thị bản sao đã xếp, giữ nguyên `items`.
   - Nhánh `"2"`: đọc đủ cả `name` và `price_text` trước khi xử lý (đảm bảo đồng bộ đầu vào); trong khối `try ... except ValueError`, gọi `add_item(items, name, price_text)` rồi in `Đã thêm <tên>` hoặc `Lỗi: <error>`.
   - Nhánh `"3"`: đọc đủ `name` và `price_text`; trong khối `try ... except ValueError`, gọi `update_price(items, name, price_text)` rồi in `Đã đổi giá <tên>: <cũ> -> <mới>` hoặc `Lỗi: <error>`.
   - Nhánh `"4"`: đọc `k_text`; trong khối `try ... except ValueError`, gọi `show_rows(cheapest(items, k_text))` hoặc `Lỗi: <error>`.
   - Nhánh `"5"`: in `Đang có {len(items)} sản phẩm. Tạm biệt!` và `break`.
   - Nhánh khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

**Mã giả vòng lặp điều phối:**

```text
items <- make_items()
lặp mãi mãi:
    show_menu()
    choice <- trim(input("Chọn chức năng (1-5): "))
    nếu choice == "1":
        show_rows(merge_sort_items(items))
    ngược lại nếu choice == "2":
        name <- input("Tên sản phẩm: ")
        price_text <- input("Giá (đồng): ")
        thử:
            added <- add_item(items, name, price_text)
            in "Đã thêm " + added
        bắt ValueError as err:
            in "Lỗi: " + err
    ngược lại nếu choice == "3":
        name <- input("Tên sản phẩm: ")
        price_text <- input("Giá mới (đồng): ")
        thử:
            (ten, cu, moi) <- update_price(items, name, price_text)
            in "Đã đổi giá " + ten + ": " + cu + " -> " + moi
        bắt ValueError as err:
            in "Lỗi: " + err
    ngược lại nếu choice == "4":
        k_text <- input("Số sản phẩm rẻ nhất: ")
        thử:
            show_rows(cheapest(items, k_text))
        bắt ValueError as err:
            in "Lỗi: " + err
    ngược lại nếu choice == "5":
        in "Đang có " + len(items) + " sản phẩm. Tạm biệt!"
        dừng vòng lặp
    ngược lại:
        in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Merge sort: giải thuật, lưu đồ, cây chia trên 6 sản phẩm

### 3.1. Giải thuật từng bước (`merge_sort_items`)

- **B1 — Cơ sở:** Nếu `len(items) <= 1`, trả về bản sao **`items[:]`** (list mới, không dùng chung tham chiếu với list đầu vào; thỏa Bẫy 3 cho cả list 0 và 1 phần tử).
- **B2 — Chia:** Tính `mid = len(items) // 2`. Cắt thành hai list con `items[:mid]` và `items[mid:]` (không sửa `items`).
- **B3 — Xếp nửa trái:** Gọi đệ quy `left = merge_sort_items(items[:mid])`.
- **B4 — Xếp nửa phải:** Gọi đệ quy `right = merge_sort_items(items[mid:])`.
- **B5 — Trộn hai nửa đã xếp:** Khởi tạo `result = []`, hai chỉ số `left_index = 0`, `right_index = 0`.
  - Chừng nào `left_index < len(left)` và `right_index < len(right)`:
    - So sánh bằng `comes_first(left[left_index], right[right_index])` (đúng khi `giá trái < giá phải`, hoặc `giá bằng nhau và tên trái <= tên phải`).
    - Nếu `True`: thêm `left[left_index]` vào `result`, tăng `left_index` (ưu tiên bên trái để giữ ổn định khi trùng hoàn toàn cả giá lẫn tên).
    - Nếu `False`: thêm `right[right_index]` vào `result`, tăng `right_index`.
  - Nối phần còn lại của `left` (nếu có) và của `right` (nếu có) vào `result` bằng `extend`.
  - Trả về `result`.

### 3.2. Lưu đồ `merge_sort_items(items)`

```text
         [ Bắt đầu: merge_sort_items(items) ]
                        │
                        ▼
               < len(items) <= 1 ? >
                 /                              Đúng              Sai
               /                                 ▼                     ▼
     [ Trả về items[:] ]    [ mid = len(items) // 2 ]
     (list mới, Bẫy 3)              │
                                    ▼
                     [ left  = merge_sort_items(items[:mid]) ]
                     [ right = merge_sort_items(items[mid:]) ]
                                    │
                                    ▼
                 [ result = []; i = 0; j = 0 ]
                                    │
                                    ▼
                 < i < len(left) và j < len(right) ? >◄───────┐
                    /                       \                  │
                  Đúng                      Sai                │
                  /                           \                │
                 ▼                             ▼               │
   < comes_first(left[i], right[j]) ? >  [ Nối left[i:] và ]   │
        /                  \             [ right[j:] vào   ]   │
      Đúng                 Sai           [ result          ]   │
      /                      \                 │               │
     ▼                        ▼                ▼               │
[Thêm left[i], i+=1]  [Thêm right[j], j+=1]  [ Trả về result ] │
     └────────────────────────┴────────────────────────────────┘
```

### 3.3. Cây chia và 5 lần trộn trên 6 sản phẩm mẫu

Dữ liệu ban đầu (`make_items()`):
`[Sữa tươi 1L:32000, Gạo ST25 5kg:165000, Nước mắm 500ml:39000, Dầu ăn 1L:52000, Mì gói thùng:105000, Bánh quy:39000]`

```text
[Sữa tươi 1L:32000, Gạo ST25 5kg:165000, Nước mắm 500ml:39000, Dầu ăn 1L:52000, Mì gói thùng:105000, Bánh quy:39000]
├── [Sữa tươi 1L:32000, Gạo ST25 5kg:165000, Nước mắm 500ml:39000]
│   ├── [Sữa tươi 1L:32000]                                     (cơ sở -> trả bản sao)
│   └── [Gạo ST25 5kg:165000, Nước mắm 500ml:39000]
│       ├── [Gạo ST25 5kg:165000]                               (cơ sở -> trả bản sao)
│       └── [Nước mắm 500ml:39000]                              (cơ sở -> trả bản sao)
└── [Dầu ăn 1L:52000, Mì gói thùng:105000, Bánh quy:39000]
    ├── [Dầu ăn 1L:52000]                                       (cơ sở -> trả bản sao)
    └── [Mì gói thùng:105000, Bánh quy:39000]
        ├── [Mì gói thùng:105000]                               (cơ sở -> trả bản sao)
        └── [Bánh quy:39000]                                    (cơ sở -> trả bản sao)
```

Thứ tự 5 lần trộn khi đệ quy quay lui:

1. **Trộn 1 (nhánh trái - phải):** `[Gạo ST25 5kg:165000]` + `[Nước mắm 500ml:39000]`
   - `165000 > 39000` → chọn phải `Nước mắm 500ml`; nối phần dư trái `Gạo ST25 5kg`.
   - Kết quả: `[Nước mắm 500ml:39000, Gạo ST25 5kg:165000]`.
2. **Trộn 2 (nhánh trái):** `[Sữa tươi 1L:32000]` + `[Nước mắm 500ml:39000, Gạo ST25 5kg:165000]`
   - `32000 <= 39000` → chọn trái `Sữa tươi 1L`; nối phần dư phải `Nước mắm 500ml, Gạo ST25 5kg`.
   - Kết quả: `[Sữa tươi 1L:32000, Nước mắm 500ml:39000, Gạo ST25 5kg:165000]`.
3. **Trộn 3 (nhánh phải - phải):** `[Mì gói thùng:105000]` + `[Bánh quy:39000]`
   - `105000 > 39000` → chọn phải `Bánh quy`; nối phần dư trái `Mì gói thùng`.
   - Kết quả: `[Bánh quy:39000, Mì gói thùng:105000]`.
4. **Trộn 4 (nhánh phải):** `[Dầu ăn 1L:52000]` + `[Bánh quy:39000, Mì gói thùng:105000]`
   - `52000 > 39000` → chọn phải `Bánh quy`.
   - `52000 <= 105000` → chọn trái `Dầu ăn 1L`; nối phần dư phải `Mì gói thùng`.
   - Kết quả: `[Bánh quy:39000, Dầu ăn 1L:52000, Mì gói thùng:105000]`.
5. **Trộn 5 (gốc):** `[Sữa tươi 1L:32000, Nước mắm 500ml:39000, Gạo ST25 5kg:165000]` + `[Bánh quy:39000, Dầu ăn 1L:52000, Mì gói thùng:105000]`
   - `Sữa tươi 1L (32000)` vs `Bánh quy (39000)` → chọn trái `Sữa tươi 1L`.
   - `Nước mắm 500ml (39000)` vs `Bánh quy (39000)` (cùng giá, so tên: `"Nước mắm 500ml" > "Bánh quy"`) → chọn phải **`Bánh quy`**.
   - `Nước mắm 500ml (39000)` vs `Dầu ăn 1L (52000)` → chọn trái `Nước mắm 500ml`.
   - `Gạo ST25 5kg (165000)` vs `Dầu ăn 1L (52000)` → chọn phải `Dầu ăn 1L`.
   - `Gạo ST25 5kg (165000)` vs `Mì gói thùng (105000)` → chọn phải `Mì gói thùng`.
   - Nối phần dư trái: `Gạo ST25 5kg`.
   - **Kết quả cuối cùng:** `[Sữa tươi 1L:32000, Bánh quy:39000, Nước mắm 500ml:39000, Dầu ăn 1L:52000, Mì gói thùng:105000, Gạo ST25 5kg:165000]`.

## 4. Ba câu hỏi kiểm tra đệ quy

Áp dụng cho `merge_sort_items(items)`:

1. **Điều kiện cơ sở (Base case) là gì và có trả đúng không?**
   - `if len(items) <= 1: return items[:]`.
   - Bao phủ cả hai trường hợp nhỏ nhất: list rỗng (`0` phần tử) và list đơn (`1` phần tử). Việc cắt lát `items[:]` tạo ra một **list mới độc lập**, tránh chia sẻ tham chiếu với đầu vào.
2. **Mỗi lời gọi đệ quy có làm bài toán nhỏ đi thực sự không?**
   - Chỉ khi `len(items) >= 2` hàm mới vượt qua điều kiện cơ sở. Khi đó `mid = len(items) // 2` luôn thỏa `1 <= mid < len(items)`, nên:
     - `len(items[:mid]) = mid < len(items)`
     - `len(items[mid:]) = len(items) - mid < len(items)`
   - Cả hai bài toán con đều thực sự nhỏ hơn bài toán cha (giảm khoảng một nửa kích thước).
3. **Mọi nhánh đệ quy có chắc chắn chạm đến cơ sở (không lặp vô hạn) không?**
   - Có. Độ dài là số nguyên không âm và giảm nghiêm ngặt sau mỗi tầng chia đôi, nên chỉ sau tối đa `⌈log₂ n⌉` tầng (với `n = 50.000` chỉ `16` tầng), mọi nhánh đều dừng tại `len <= 1`.

**Điều gì xảy ra nếu cơ sở viết `if len(items) == 1:` (bỏ trường hợp `0`)?**
- Khi gặp list rỗng `items = []`, `len([]) == 1` là `False`.
- Hàm tính `mid = 0 // 2 = 0`, rồi liên tục gọi `merge_sort_items([][:0])` (vẫn là list rỗng `[]` độ dài `0` — bài toán **không hề nhỏ đi**).
- Chương trình sẽ đệ quy vô hạn cho đến khi Python ném lỗi **`RecursionError: maximum recursion depth exceeded`**.
- *(Ghi chú thêm: nếu dùng `return items` thay vì `return items[:]`, bẫy 3 sẽ trượt vì `merge_sort_items(one) is one` thành `True`.)*

## 5. Big-O và so sánh với Selection sort

Gọi `n` là số sản phẩm trong bảng:

- **Merge sort (`merge_sort_items`):**
  - **Thời gian:** **O(n log n)** trong mọi trường hợp (tốt nhất, trung bình, xấu nhất). Cây chia có chiều cao `log₂ n`; mỗi tầng đều duyệt trộn tổng cộng `n` phần tử.
  - **Bộ nhớ phụ:** **O(n)** (dùng để tạo các list con khi cắt lát `items[:mid]`, `items[mid:]` và list `result` mới ở mỗi lần trộn; ngăn xếp đệ quy chỉ chiếm `O(log n)`).
- **Selection sort (bản cũ):**
  - **Thời gian:** **O(n²)** trong mọi trường hợp (luôn thực hiện `n(n - 1) / 2` phép so sánh để tìm phần tử nhỏ nhất).
  - **Bộ nhớ phụ:** **O(1)** (đổi chỗ trực tiếp ngay trên list gốc, nên **làm mất thứ tự gốc** của ngành hàng gửi và không ổn định).

**So sánh cụ thể khi `n = 50.000` sản phẩm (dữ liệu sinh ngẫu nhiên `random.Random(2)`):**

| Tiêu chí | Selection sort (cũ) | Merge sort (`merge_sort_items`) |
|---|---|---|
| Số phép so sánh lý thuyết | `n(n - 1) / 2 = 1.249.975.000` | `≈ n · log₂ n ≈ 780.482` |
| Số lần gọi `comes_first` thực tế | `1.249.975.000` (cố định) | **`717.911`** (ít hơn **~1.741 lần**) |
| Thời gian chạy Python | Hàng chục giây đến vài phút (quá giới hạn 3 giây) | **`0,45 s`** (đạt yêu cầu < 3 giây) |
| Giữ nguyên bảng gốc | Không (xáo trộn list đầu vào) | Có (trả list mới, kể cả `len <= 1`) |
| Tính ổn định / phá hòa | Không ổn định | Ổn định (`comes_first` so giá rồi đến tên) |

**Độ phức tạp các thao tác khác trong CLI:**
- `find_index`, `add_item`, `update_price`: **O(n)** thời gian (duyệt tuyến tính kiểm tra trùng/tìm vị trí), **O(1)** bộ nhớ phụ.
- `check_price`: **O(1)** thời gian và bộ nhớ (độ dài chuỗi giá nhỏ cố định).
- `cheapest(items, k_text)`: **O(n log n)** thời gian và **O(n)** bộ nhớ phụ (do gọi `merge_sort_items`).
