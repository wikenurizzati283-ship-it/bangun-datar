from belah_ketupat.core import hitung_keliling, hitung_luas


def main() -> None:
    diagonal_1 = float(input("Masukkan diagonal pertama belah ketupat: "))
    diagonal_2 = float(input("Masukkan diagonal kedua belah ketupat: "))
    sisi = float(input("Masukkan panjang sisi belah ketupat: "))

    print(f"Luas belah ketupat: {hitung_luas(diagonal_1, diagonal_2):.2f}")
    print(f"Keliling belah ketupat: {hitung_keliling(sisi):.2f}")


if __name__ == "__main__":
    main()