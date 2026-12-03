import os

import persegi.view
import jajar_genjang.view
import trapesium.view
import segitiga_kaki.view
import segitiga_sisi.view
import belah_ketupat.view
import segi_lima.view
import segi_enam.view


def tampilkan_menu() -> None:
    while True:
        print("Kalkulator Bangun Datar")
        print("-----------------------")
        print("1. Persegi ")
        print("2. Jajar Genjang")
        print("3. Trapesium")
        print("4. Segitiga sama kaki")
        print("5. Segitiga sisi")
        print("6. Belah Ketupat")   
        print("7. segi Lima")
        print("8. segi Enam")
        print("0. Keluar")

        pilihan: int = int(input("Masukkan opsi: "))

        match pilihan:
            case 1:
                os.system("cls")
                persegi.view.main()
            case 2:
                os.system("cls")
                jajar_genjang.view.main()
            case 3:
                os.system("cls")
                trapesium.view.main()
            case 4:
                os.system("cls")
                segitiga_kaki.view.main()
            case 5:
                os.system("cls")
                segitiga_sisi.view.main()
            case 6:
                os.system("cls")
                belah_ketupat.view.main()
            case 7:
                os.system("cls")
                segi_lima.view.main()
            case 8:
                os.system("cls")
                segi_enam.view.main()
            case 0:
                os.system("cls")
                print("Terima kasih")
                break
            case _:
                print("Pilihan tidak valid")