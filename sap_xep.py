"""Chỉnh sửa thứ tự danh sách phát: danh sách liên kết đơn, mỗi node giữ chuỗi "MÃ_BÀI - TÊN_BÀI"."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class EditablePlaylist:
    def __init__(self):
        self.head = None    # bài đầu danh sách phát
        self.tail = None    # bài cuối danh sách phát
        self.size = 0       # số bài

    def _find_node(self, clean_code):
        """Tìm node có mã clean_code; trả về (node đứng trước, node tìm thấy) hoặc (None, None)."""
        prev = None
        current = self.head
        while current is not None:
            if current.value.split(" - ", 1)[0] == clean_code:
                return prev, current
            prev = current
            current = current.next
        return None, None

    def add_song(self, code, title):
        """Thêm một bài vào cuối danh sách phát. Trả về thông báo (xem đề, mục 2.1)."""
        clean_code = code.strip().upper()
        clean_title = title.strip()
        _, existing = self._find_node(clean_code)
        if existing is not None:
            return f"Bài {clean_code} đã có trong danh sách phát."
        song_text = f"{clean_code} - {clean_title}"
        new_node = Node(song_text)
        # Nối node mới vào cuối bằng tail trong O(1)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1
        return f"Đã thêm: {song_text}"

    def insert_after(self, after_code, code, title):
        """Chèn một bài mới ngay sau bài có mã after_code. Trả về thông báo (xem đề, mục 2.2)."""
        clean_after = after_code.strip().upper()
        clean_code = code.strip().upper()
        clean_title = title.strip()
        # Kiểm tra trùng mã trước khi tìm bài mốc
        _, existing = self._find_node(clean_code)
        if existing is not None:
            return f"Bài {clean_code} đã có trong danh sách phát."
        _, anchor = self._find_node(clean_after)
        if anchor is None:
            return f"Không tìm thấy bài {clean_after} để chèn sau."
        song_text = f"{clean_code} - {clean_title}"
        new_node = Node(song_text)
        # Gán liên kết theo đúng thứ tự: nối node mới sang phần sau trước, rồi mới nối node mốc sang node mới
        new_node.next = anchor.next
        anchor.next = new_node
        # Nếu chèn sau node cuối thì dời tail sang node mới
        if anchor is self.tail:
            self.tail = new_node
        self.size += 1
        return f"Đã chèn: {song_text} (sau {clean_after})"

    def move_to_top(self, code):
        """Đưa bài có mã code lên đầu danh sách phát. Trả về thông báo (xem đề, mục 2.3)."""
        clean_code = code.strip().upper()
        prev, current = self._find_node(clean_code)
        if current is None:
            return f"Không tìm thấy bài {clean_code} trong danh sách phát."
        if current is self.head:
            return f"Bài {clean_code} đã ở đầu danh sách phát."
        # Gỡ chính node current ra khỏi vị trí hiện tại
        prev.next = current.next
        # Nếu gỡ node cuối thì lùi tail về prev (lúc này prev.next đã là None)
        if current is self.tail:
            self.tail = prev
        # Nối chính node current lên đầu danh sách
        current.next = self.head
        self.head = current
        return f"Đã đưa lên đầu: {current.value}"

    def to_lines(self):
        """Trả về list các dòng hiển thị danh sách phát (xem đề, mục 2.4)."""
        if self.head is None:
            return ["Danh sách phát đang trống."]
        lines = []
        index = 1
        current = self.head
        while current is not None:
            lines.append(f"{index}. {current.value}")
            current = current.next
            index += 1
        return lines


if __name__ == "__main__":
    playlist = EditablePlaylist()
    print(playlist.add_song("ZM001", "Bình minh trên phố"))
    print(playlist.add_song("  zm002 ", " Mưa đêm "))
    print(playlist.add_song("ZM003", "Đường về nhà"))
    print(playlist.insert_after("zm001", "ZM004", "Phố cũ"))
    print(playlist.insert_after("ZM999", "ZM005", "Gió qua thềm"))
    print(playlist.insert_after("ZM002", "zm004", "Phố cũ"))
    print(playlist.insert_after("ZM003", "ZM005", "Gió qua thềm"))
    print(playlist.add_song("ZM006", "Ngày nắng"))
    for line in playlist.to_lines():
        print(line)
    print(playlist.move_to_top("ZM001"))
    print(playlist.move_to_top("ZM999"))
    print(playlist.move_to_top("zm006"))
    print(playlist.add_song("ZM007", "Đêm thành phố"))
    for line in playlist.to_lines():
        print(line)
    print("Số bài:", playlist.size, "| bài cuối:", playlist.tail.value)
