from phan_trang import get_page, total_pages


def main():
    orders = ["DH8001", "DH8002", "DH8003", "DH8004", "DH8005", "DH8006", "DH8007"]
    snapshot = list(orders)

    # 1. Tổng số trang
    assert total_pages(7, 3) == 3
    assert total_pages(6, 3) == 2
    assert total_pages(0, 3) == 0

    # 2. Các trang hợp lệ (mới nhất trước, trang cuối thiếu đơn)
    assert get_page(orders, 1, 3) == ["DH8007", "DH8006", "DH8005"]
    assert get_page(orders, 2, 3) == ["DH8004", "DH8003", "DH8002"]
    assert get_page(orders, 3, 3) == ["DH8001"]

    # 3. Trang không tồn tại (0, số âm, vượt quá tổng trang)
    assert get_page(orders, 0, 3) == []
    assert get_page(orders, -2, 3) == []
    assert get_page(orders, 4, 3) == []

    # 4. Danh sách rỗng
    assert get_page([], 1, 3) == []

    # 5. Không làm biến đổi list đầu vào
    assert orders == snapshot

    print("Đạt cả 5 mục kiểm tra.")


if __name__ == "__main__":
    main()