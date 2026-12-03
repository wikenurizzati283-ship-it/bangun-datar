from segitiga_siku.core import (
    hitung_keliling_segitiga_sku,
    hitung_luas_segitiga_sku,
)


def main() -> None:
    alas = float(input("Masukkan alas segitiga siku-siku: "))
    tinggi = float(input("Masukkan tinggi segitiga siku-siku: "))

    print(f"Luas segitiga siku-siku: {hitung_luas_segitiga_sku(alas, tinggi):.2f}")
    print(f"Keliling segitiga siku-siku: {hitung_keliling_segitiga_sku(alas, tinggi):.2f}")


if __name__ == "__main__":
    main()