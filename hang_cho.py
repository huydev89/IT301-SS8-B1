class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class PlayQueue:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def add_song(self, code, title):
        code = code.strip().upper()
        title = title.strip()
        cur = self.head
        while cur is not None:
            if cur.value.split(" - ")[0] == code:
                return f"Bài {code} đã có trong hàng chờ."
            cur = cur.next
        song = f"{code} - {title}"
        node = Node(song)
        if self.head is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self.size += 1
        return f"Đã thêm: {song}"

    def play_next(self):
        if self.head is None:
            return "Hàng chờ đang trống, không có bài để phát."
        song = self.head.value
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self.size -= 1
        return f"Đang phát: {song}"

    def remove_song(self, code):
        code = code.strip().upper()
        prev = None
        cur = self.head
        while cur is not None:
            if cur.value.split(" - ")[0] == code:
                if prev is None:
                    self.head = cur.next
                else:
                    prev.next = cur.next
                if cur is self.tail:
                    self.tail = prev
                self.size -= 1
                return f"Đã bỏ: {cur.value}"
            prev = cur
            cur = cur.next
        return f"Không tìm thấy bài {code} trong hàng chờ."

    def to_lines(self):
        if self.head is None:
            return ["Hàng chờ đang trống."]
        lines = []
        cur = self.head
        i = 1
        while cur is not None:
            lines.append(f"{i}. {cur.value}")
            cur = cur.next
            i += 1
        return lines


if __name__ == "__main__":
    queue = PlayQueue()
    print(queue.add_song("ZM001", "Bình minh trên phố"))
    print(queue.add_song("  zm002 ", " Mưa đêm "))
    print(queue.add_song("ZM003", "Đường về nhà"))
    print(queue.add_song("zm001", "Bình minh trên phố"))
    print(queue.remove_song("ZM999"))
    print(queue.remove_song("zm003"))
    print(queue.add_song("ZM004", "Phố cũ"))
    for line in queue.to_lines():
        print(line)
    print("Số bài đang chờ:", queue.size)
    print(queue.play_next())
    print(queue.play_next())
    print(queue.play_next())
    print(queue.play_next())
    for line in queue.to_lines():
        print(line)
