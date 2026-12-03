import os

import belah_ketupat.view
import lingkaran.view
import persegi_panjang.view
import segi_enam.view
import segi_lima.view
import segitiga_sisi.view
import segitiga_siku.view


def tampilkan_menu() -> None:
    while True:
        print("Kalkulator Bangun Datar")
        print("-----------------------")
        print("1. Persegi Panjang")
        print("2. Segitiga Siku-Siku")
        print("3. Lingkaran")
        print("4. Belah Ketupat")
        print("5. Segitiga Sama Sisi")
        print("6. Segi Lima")   
        print("7. segi Enam")
        print("0. Keluar")

        pilihan: int = int(input("Masukkan opsi: "))

        match pilihan:
            case 1:
                os.system("cls")
                persegi_panjang.view.main()
            case 2:
                os.system("cls")
                segitiga_siku.view.main()
            case 3:
                os.system("cls")
                lingkaran.view.tampilkan_submenu()
            case 4:
                os.system("cls")
                belah_ketupat.view.main()
            case 5:
                os.system("cls")
                segitiga_sisi.view.main()
            case 6:
                os.system("cls")
                segi_lima.view.main()
            case 7:
                os.system("cls")
                segi_enam.view.main()
            case 0:
                os.system("cls")
                print("Terima kasih")
                break
            case _:
                print("Pilihan tidak valid")