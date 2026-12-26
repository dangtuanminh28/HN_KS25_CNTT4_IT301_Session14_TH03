"""Gom đơn thuốc theo khách cho Nhà thuốc An Khang: tạo đơn, tra đơn của khách, thuốc mua nhiều nhất, hủy đơn."""


def make_book():
    """Có sẵn. Sổ đơn mẫu: 3 đơn của 2 khách."""
    book = {"orders": {}, "by_phone": {}, "next": 1}
    for phone, items in (("0912345678", "PARA x2, VITC x1"), ("0987654321", "AMOX x1"), ("0912345678", "VITC x3")):
        add_order(book, phone, items)
    return book

def check_phone(phone_text):
    phone = "".join(phone_text.split())
    if len(phone) != 10 or not phone.isdigit() or not phone.startswith("0"):
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")
    return phone

def parse_items(text):
    """List (mã thuốc, số lượng) từ chuỗi kiểu "PARA x2, VITC x1"."""
    items = []
    seen = []
    raw_entries = text.split(",")
    for part in raw_entries:
        part = part.strip()
        words = part.split()
        if len(words) != 2:
            raise ValueError(f"Dòng thuốc sai dạng: {part}")
        code = words[0] # PARA
        qty_word = words[1] # x2
        if len(code) < 2 or len(code) > 8 or not code.isalnum():
            raise ValueError(f"Dòng thuốc sai dạng: {part}")
        if qty_word[0] not in "xX" or not qty_word[1:].isdigit():
            raise ValueError(f"Dòng thuốc sai dạng: {part}")
        qty = int(qty_word[1:])
        if qty < 1 or qty > 10:
            raise ValueError(f"Dòng thuốc sai dạng: {part}")
        code = code.upper()
        if code in seen:
            raise ValueError(f"Thuốc lặp trong đơn: {code}")
        seen.append(code)
        items.append((code, qty))
    return items


def add_order(book, phone_text, items_text):
    """Tạo đơn mới; trả mã đơn DTxxxx. Kiểm tra xong mới lấy mã nên đơn lỗi không làm mã nhảy số."""
    phone = check_phone(phone_text)
    items = parse_items(items_text)
    code = "DT" + str(book["next"]).zfill(4)
    book["next"] += 1
    book["orders"][code] = (phone, items)
    if phone not in book["by_phone"]:
        book["by_phone"][phone] = []
    book["by_phone"][phone].append(code)
    return code


def orders_of(book, phone_text):
    """List mã đơn của khách theo thứ tự tạo; chưa có đơn báo ValueError("Khách <số> chưa có đơn")."""
    phone = check_phone(phone_text)
    if phone not in book["by_phone"]:
        raise ValueError(f"Khách {phone} chưa có đơn")
    list_order = list(book["by_phone"][phone])
    return list_order


def top_medicine(book, phone_text):
    """(mã thuốc, tổng số lượng) khách mua nhiều nhất; bằng nhau thì thuốc xuất hiện trước."""
    totals = {}
    for order_code in orders_of(book, phone_text):
        for medicine, qty in book["orders"][order_code][1]:
            if medicine in totals:
                totals[medicine] += qty
            else:
                totals[medicine] = qty
    best_medicine = None
    best_total = 0
    for medicine in totals:
        if totals[medicine] > best_total:
            best_medicine = medicine
            best_total = totals[medicine]
    return best_medicine, best_total


def cancel_order(book, order_text):
    """Hủy đơn; trả số điện thoại của đơn. Không có đơn báo ValueError("Không có đơn <MÃ>")."""
    order_code = order_text.strip().upper()
    if order_code not in book["orders"]:
        raise ValueError(f"Không có đơn {order_code}")
    phone = book["orders"][order_code][0]
    del book["orders"][order_code]
    phone_orders = book["by_phone"][phone]
    phone_orders.remove(order_code)
    if len(phone_orders) == 0:
        del book["by_phone"][phone]
    return phone