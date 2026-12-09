# Phân tích và thiết kế: sắp xếp lại danh sách phát

## 1. Input / Output

| Chức năng | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| add_song(code, title) | code, title (str) | Đã thêm: MÃ - TÊN (chuẩn hóa mã chữ hoa, bỏ khoảng trắng hai đầu) | Trùng mã: Bài MÃ đã có trong danh sách phát. (không thêm); danh sách rỗng cập nhật cả head và tail |
| insert_after(after_code, code, title) | after_code, code, title (str) | Đã chèn: MÃ - TÊN (sau MÃ_MỐC) | Kiểm tra trùng trước: trùng mã trả Bài MÃ đã có trong danh sách phát.; không thấy mốc hoặc rỗng trả Không tìm thấy bài MÃ_MỐC để chèn sau.; chèn sau bài cuối phải dời tail sang node mới |
| move_to_top(code) | code (str) | Đã đưa lên đầu: MÃ - TÊN (giữ nguyên node và size) | Đã ở đầu (kể cả 1 bài): Bài MÃ đã ở đầu danh sách phát.; không thấy hoặc rỗng: Không tìm thấy bài MÃ trong danh sách phát.; đưa bài cuối lên đầu phải lùi tail về node trước và đặt tail.next là None |
| to_lines() | Không có | List các dòng đánh số từ 1 dạng i. MÃ - TÊN | Danh sách trống trả về ["Danh sách phát đang trống."] |

## 2. Giải pháp

### insert_after: thứ tự gán hai liên kết, hình vẽ khi gán ngược thứ tự

Thứ tự gán đúng:
1. Gán new_node.next = anchor.next trước để node mới giữ liên kết tới phần sau của danh sách.
2. Sau đó mới gán anchor.next = new_node để nối bài mốc sang node mới (nếu anchor là tail thì cập nhật tail = new_node).

Hình vẽ khi gán ngược thứ tự (chèn ZM004 sau ZM001 trên ZM001 - ZM002 - ZM003 - None):
Ban đầu:     ZM001 (anchor) - ZM002 - ZM003 - None
Gán sai 1:   anchor.next = ZM004 làm đứt đường nối sang ZM002 (cả đoạn ZM002 - ZM003 - None bị rơi mất)
Gán sai 2:   ZM004.next = anchor.next (lúc này anchor.next chính là ZM004) nên ZM004 tự trỏ vào chính nó tạo vòng lặp vô hạn: ZM001 - ZM004 - ZM004 - ...

### move_to_top: node cần giữ khi duyệt, hình vẽ hai trường hợp (bài ở giữa, bài ở cuối)

Node cần giữ khi duyệt: cần giữ thêm node prev (đứng ngay trước current) vì danh sách liên kết đơn không có liên kết ngược; muốn gỡ current phải đổi prev.next sang current.next.

Trường hợp 1 (bài ở giữa, đưa ZM002 lên đầu):
Trước: head: ZM001 (prev) - ZM002 (current) - ZM003 (tail) - None
Sửa 3 liên kết: prev.next = current.next (ZM001 nối sang ZM003); current.next = head (ZM002 nối sang ZM001); head = current.
Sau:   head: ZM002 - ZM001 - ZM003 (tail) - None

Trường hợp 2 (bài ở cuối, đưa ZM003 lên đầu):
Trước: head: ZM001 - ZM002 (prev) - ZM003 (current, tail) - None
Sửa 4 con trỏ: prev.next = current.next (ZM002.next thành None); tail = prev (lùi tail về ZM002); current.next = head (ZM003 nối sang ZM001); head = current.
Sau:   head: ZM003 - ZM001 - ZM002 (tail) - None

## 3. Mã giả

### insert_after

Chuẩn hóa clean_after, clean_code (bỏ khoảng trắng, chữ hoa) và clean_title (bỏ khoảng trắng)
Tìm clean_code trong danh sách; nếu đã có trả về "Bài clean_code đã có trong danh sách phát."
Tìm node mốc anchor có mã clean_after; nếu không có trả về "Không tìm thấy bài clean_after để chèn sau."
Tạo node mới new_node với giá trị "clean_code - clean_title"
Gán new_node.next = anchor.next
Gán anchor.next = new_node
Nếu anchor là self.tail thì gán self.tail = new_node
Tăng self.size thêm 1 và trả về "Đã chèn: clean_code - clean_title (sau clean_after)"

### move_to_top

Chuẩn hóa clean_code (bỏ khoảng trắng, chữ hoa)
Duyệt danh sách giữ cặp (prev, current) cho đến khi gặp clean_code
Nếu current là None trả về "Không tìm thấy bài clean_code trong danh sách phát."
Nếu current là self.head trả về "Bài clean_code đã ở đầu danh sách phát."
Gán prev.next = current.next
Nếu current là self.tail thì gán self.tail = prev
Gán current.next = self.head
Gán self.head = current
Trả về "Đã đưa lên đầu: " + current.value

## 4. Big-O thời gian (n là số bài)

| Chức năng | Big-O | Lý do |
|---|---|---|
| add_song | O(n) | Nối vào cuối bằng tail tốn O(1), nhưng kiểm tra mã trùng phải duyệt danh sách tốn O(n) |
| insert_after | O(n) | Kiểm tra trùng và tìm bài mốc tốn O(n); bước chèn sửa liên kết tốn O(1) |
| move_to_top | O(n) | Tìm bài cần đưa lên tốn O(n); bước gỡ và nối lên đầu tốn O(1) |
| to_lines | O(n) | Phải duyệt qua toàn bộ n node để tạo danh sách các dòng |

Trong move_to_top: phần tìm tốn O(n), phần gỡ và nối tốn O(1).

So với list Python: cả hai đều tốn O(n) ở bước tìm vị trí bài theo mã, nhưng khác nhau ở bước di chuyển bài lên đầu: list Python phải dời toàn bộ các phần tử đứng trước sang phải tốn O(n) lần dịch chuyển, còn danh sách liên kết đơn chỉ sửa 3 đến 4 liên kết tại chỗ tốn O(1) mà không dịch bất kỳ phần tử nào.
