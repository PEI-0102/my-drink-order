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


if __name__ == "__main__":
    subtotal = calc_subtotal(ORDER)
    print(f"飲料小計：{subtotal} 元")
    discounted = apply_discount(subtotal)
    print(f"折扣後金額：{discounted} 元")
