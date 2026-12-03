from persegi.core import hitung_keliling, hitung_luas


def main() -> None:
    sisi = float(input("Masukkan panjang sisi persegi: "))

    print(f"Luas persegi: {hitung_luas(sisi):.2f}")
    print(f"Keliling persegi: {hitung_keliling(sisi):.2f}")


if __name__ == "__main__":
    main()