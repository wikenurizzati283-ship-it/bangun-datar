from .core import hitung_keliling, hitung_luas


def tampilkan_menu():
    print("            PROGRAM TRAPESIUM            ")
    try:
        sisi_atas = float(input("Masukkan panjang sisi atas / sejajar a (cm): "))
        sisi_bawah = float(input("Masukkan panjang sisi bawah / sejajar b (cm): "))
        tinggi = float(input("Masukkan tinggi trapesium (cm): "))
        sisi_kiri = float(input("Masukkan panjang sisi miring kiri (cm): "))
        sisi_kanan = float(input("Masukkan panjang sisi miring kanan (cm): "))

        if (
            sisi_atas <= 0
            or sisi_bawah <= 0
            or tinggi <= 0
            or sisi_kiri <= 0
            or sisi_kanan <= 0
        ):
            print("Semua nilai ukuran harus lebih besar dari 0!")
            return

        luas = hitung_luas(sisi_atas, sisi_bawah, tinggi)
        keliling = hitung_keliling(sisi_atas, sisi_bawah, sisi_kiri, sisi_kanan)

        print("-" * 41)
        print(
            f"Hasil Perhitungan Trapesium "
            f"(a = {sisi_atas} cm, b = {sisi_bawah} cm, t = {tinggi} cm, "
            f"kiri = {sisi_kiri} cm, kanan = {sisi_kanan} cm):"
        )
        print(f"Luas     = {luas:.2f} cm²")
        print(f"Keliling = {keliling:.2f} cm")
    except ValueError:
        print("Input harus berupa angka!")