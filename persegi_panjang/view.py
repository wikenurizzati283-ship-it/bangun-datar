from persegi_panjang.core import hitung_keliling, hitung_luas


def main() -> None:
    panjang = float(input("Masukkan panjang persegi panjang: "))
    lebar = float(input("Masukkan lebar persegi panjang: "))

    print(f"Luas persegi panjang: {hitung_luas(panjang, lebar)}")
    print(f"Keliling persegi panjang: {hitung_keliling(panjang, lebar)}")


if __name__ == "__main__":
    main()