"""飲料訂單計算機"""

# 每筆資料：(品名, 單價, 數量)
ORDER = [
    ("珍珠奶茶", 55, 2),
    ("四季春茶", 30, 3),
    ("檸檬紅茶", 50, 1),
]

DISCOUNT_THRESHOLD = 200


def calc_subtotal(order):
    """計算所有飲料的小計。"""
    return sum(price * qty for _, price, qty in order)


def apply_discount(subtotal):
    """滿 200 元打 9 折，未滿則維持原價。"""
    if subtotal >= DISCOUNT_THRESHOLD:
        return subtotal * 9 // 10
    return subtotal


def delivery_fee(distance_km):
    """3 公里以內外送費 30 元，超過則 60 元；最遠 10 公里。"""
    if not isinstance(distance_km, (int, float)):
        raise ValueError("距離必須是數字")
    if distance_km <= 0 or distance_km > 10:
        raise ValueError("距離必須大於 0 且不超過 10 公里")
    if distance_km <= 3:
        return 30
    return 60


def validate_order(order):
    """檢查訂單不可為空，單價與數量必須是正整數。"""
    if not order:
        raise ValueError("訂單不可為空")
    for name, price, qty in order:
        if not isinstance(price, int) or price <= 0:
            raise ValueError(f"{name} 的單價必須是正整數")
        if not isinstance(qty, int) or qty <= 0:
            raise ValueError(f"{name} 的數量必須是正整數")


def calc_total(order, distance_km):
    """計算應付總額：折扣後金額加外送費。"""
    validate_order(order)
    return apply_discount(calc_subtotal(order)) + delivery_fee(distance_km)


def make_receipt(order, distance_km):
    """產生完整的收據文字。"""
    total = calc_total(order, distance_km)
    subtotal = calc_subtotal(order)
    lines = ["===== 飲料訂單收據 ====="]
    for name, price, qty in order:
        lines.append(f"{name}  {price} 元 x {qty} = {price * qty} 元")
    lines.append("------------------------")
    lines.append(f"飲料小計：{subtotal} 元")
    lines.append(f"折扣金額：{subtotal - apply_discount(subtotal)} 元")
    lines.append(f"外送費：{delivery_fee(distance_km)} 元")
    lines.append(f"應付總額：{total} 元")
    return "\n".join(lines)


if __name__ == "__main__":
    try:
        print(make_receipt(ORDER, 2))
    except ValueError as error:
        print(f"訂單錯誤：{error}")
