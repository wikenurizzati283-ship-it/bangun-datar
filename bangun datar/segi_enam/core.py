import math


def hitung_luas(sisi):
    """
    Menghitung luas segi enam beraturan (hexagon).
    Rumus: (3 * sqrt(3) / 2) * s^2
    """
    return (3 * math.sqrt(3) / 2) * (sisi ** 2)


def hitung_keliling(sisi):
    """
    Menghitung keliling segi enam beraturan.
    Rumus: 6 * sisi
    """
    return 6 * sisi