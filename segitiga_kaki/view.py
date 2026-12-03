from segitiga_kaki.core import (
    hitung_keliling_segitiga_kaki,
    hitung_luas_segitiga_kaki,
)


def main() -> None:
    alas = float(input("Masukkan alas segitiga sama kaki: "))
    tinggi = float(input("Masukkan tinggi segitiga sama kaki: "))

    print(f"Luas segitiga sama kaki: {hitung_luas_segitiga_kaki(alas, tinggi):.2f}")
    print(
        f"Keliling segitiga sama kaki: "
        f"{hitung_keliling_segitiga_kaki(alas, tinggi):.2f}"
    )


if __name__ == "__main__":
    main()