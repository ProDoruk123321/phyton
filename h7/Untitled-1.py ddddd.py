def can_azalt(can, hasar):
    kalan_can = can - hasar

    if kalan_can < 0:
        kalan_can = 0

    return kalan_can


kalan_can = can_azalt(100, 35)

print("Kalan can:", kalan_can)