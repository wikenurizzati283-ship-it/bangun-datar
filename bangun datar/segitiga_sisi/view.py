from segitiga_sisi.core import hitung_keliling, hitung_luas


def main() -> None:
    sisi = float(input("Masukkan panjang sisi segitiga sama sisi: "))

    print(f"Luas segitiga sama sisi: {hitung_luas(sisi):.2f}")
    print(f"Keliling segitiga sama sisi: {hitung_keliling(sisi):.2f}")


if __name__ == "__main__":
    main()