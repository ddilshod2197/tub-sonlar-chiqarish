def tub_son_tekshir(san):
    if san < 2:
        return False
    for i in range(2, int(san ** 0.5) + 1):
        if san % i == 0:
            return False
    return True

# Test qilish
print(tub_son_tekshir(11))  # True
print(tub_son_tekshir(15))  # False
