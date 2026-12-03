from .core import hitung_keliling, hitung_luas


def tampilkan_menu():
    print("         PROGRAM JAJAR GENJANG           ")
    try:
        alas = float(input("Masukkan panjang alas (cm): "))
        tinggi = float(input("Masukkan tinggi (cm): "))
        sisi_miring = float(input("Masukkan panjang sisi miring (cm): "))

        if alas <= 0 or tinggi <= 0 or sisi_miring <= 0:
            print("Semua nilai ukuran harus lebih besar dari 0!")
            return

        luas = hitung_luas(alas, tinggi)
        keliling = hitung_keliling(alas, sisi_miring)

        print("-" * 41)
        print(
            f"Hasil Perhitungan Jajar Genjang "
            f"(alas = {alas} cm, tinggi = {tinggi} cm, "
            f"sisi miring = {sisi_miring} cm):"
        )
        print(f"Luas     = {luas:.2f} cm²")
        print(f"Keliling = {keliling:.2f} cm")
    except ValueError:
        print("Input harus berupa angka!")
