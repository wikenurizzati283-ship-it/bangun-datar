from .core import hitung_luas, hitung_keliling

def tampilkan_menu():
    print("      PROGRAM SEGI LIMA (PENTAGON)     ")
    try:
        sisi = float(input("Masukkan panjang sisi segi lima (cm): "))
        if sisi <= 0:
            print("Panjang sisi harus lebih besar dari 0!")
            return
            
        luas = hitung_luas(sisi)
        keliling = hitung_keliling(sisi)
        
        print("-" * 39)
        print(f"Hasil Perhitungan Segi Lima (sisi = {sisi} cm):")
        print(f"Luas     = {luas:.2f} cm²")
        print(f"Keliling = {keliling:.2f} cm")
    except ValueError:
        print("Input harus berupa angka!")
