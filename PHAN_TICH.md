PHÂN TÍCH VÀ THIẾT KẾ

1. Input / Output
- add_song(code, title): vào str, str -> bỏ khoảng trắng, in hoa mã, thêm cuối; trùng mã -> báo đã có.
- play_next(): lấy bài ở head; rỗng -> báo trống (head = tail = None).
- remove_song(code): vào str -> gỡ node trùng mã; không thấy -> báo không tìm thấy.
- to_lines(): trả list dòng đánh số từ 1; rỗng -> ["Hàng chờ đang trống."].

2. Giải pháp cho remove_song
Dùng 2 con trỏ cur và prev. Sửa head nếu bỏ đầu (prev == None); sửa tail = prev nếu bỏ cuối (cur == tail).
- Bỏ đầu (A): head = B (B -> C -> None)
- Bỏ giữa (B): A.next = C (A -> C -> None)
- Bỏ cuối (C): B.next = None, tail = B (A -> B -> None)

3. Mã giả
add_song: chuẩn hóa -> duyệt kiểm tra trùng -> nối vào tail (rỗng thì head = tail = node), size += 1.
remove_song: duyệt cur, prev -> thấy mã thì nối prev.next = cur.next (hoặc sửa head nếu prev == None), cập nhật tail = prev nếu bỏ cuối, size -= 1.

4. Big-O (n là số bài)
- add_song: O(n) do kiểm tra trùng mã (nối cuối O(1)).
- play_next: O(1).
- remove_song: O(n).
- to_lines: O(n).
