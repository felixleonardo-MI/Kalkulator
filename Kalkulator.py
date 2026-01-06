def penjumlahan(a, b):
    return a + b

def pengurangan(a, b):
    return a - b

def perkalian(a, b):
    return a * b

def pembagian(a, b):
    if b == 0:
        return "tidak bisa dibagi dengan nol"
    return a / b


while True:
    print("===== MENU KALKULATOR =====")
    print("1. Penjumlahan")
    print("2. Pengurangan")
    print("3. Perkalian")
    print("4. Pembagian")
    print("5. Keluar")

    pilihan = input("Pilih menu (1-5): ")

    if pilihan == "5":
        print("Terima kasih, program selesai.")
        break

    if pilihan in ["1", "2", "3", "4"]:
        a = float(input("Masukkan bilangan pertama: "))
        b = float(input("Masukkan bilangan kedua: "))

        if pilihan == "1":
            print("Hasil penjumlahan:", penjumlahan(a, b))

        elif pilihan == "2":
            print("Hasil pengurangan:", pengurangan(a, b))

        elif pilihan == "3":
            print("Hasil perkalian:", perkalian(a, b))

        elif pilihan == "4":
            print("Hasil pembagian:", pembagian(a, b))

    else:
        print("Menu tidak valid!")

    print()  

