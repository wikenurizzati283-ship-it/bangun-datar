import math

def hitung_luas(sisi):
    """
    Menghitung luas segii lima beraturan (pentagon).
    Rumus: (1/4) * sqrt(5 * (5 + 2 * sqrt(5))) * s^2
    """
    return 0.25 * math.sqrt(5 * (5 + 2 * math.sqrt(5))) * (sisi ** 2)

def hitung_keliling(sisi):
    """
    Menghitunng keliling segi lima beraturan.
    Rumus: 5 * sisi
    """
    return 5 * sisi