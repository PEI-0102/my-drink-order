"""飲料訂單計算機"""

# 每筆資料：(品名, 單價, 數量)
ORDER = [
    ("珍珠奶茶", 55, 2),
    ("四季春茶", 30, 3),
    ("檸檬紅茶", 50, 1),
]


def calc_subtotal(order):
    """計算所有飲料的小計。"""
    return sum(price * qty for _, price, qty in order)


if __name__ == "__main__":
    subtotal = calc_subtotal(ORDER)
    print(f"飲料小計：{subtotal} 元")
