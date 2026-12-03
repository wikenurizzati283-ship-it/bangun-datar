import math


def hitung_luas_segitiga_kaki(alas: float, tinggi: float) -> float:
    return 0.5 * alas * tinggi


def hitung_sisi_sama(alas: float, tinggi: float) -> float:
    return math.sqrt((alas / 2) ** 2 + tinggi**2)


def hitung_keliling_segitiga_kaki(alas: float, tinggi: float) -> float:
    return alas + 2 * hitung_sisi_sama(alas, tinggi)