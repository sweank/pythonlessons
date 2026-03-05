

def add_ints(a: int, b: int) -> int:
    if not isinstance(a, int) or not isinstance(b, int):
        raise TypeError("a и b должны быть целыми числами (int)")
    return a + b