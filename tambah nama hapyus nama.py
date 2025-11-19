
daftar_nama = []

while True:
    print("\n===== MENU =====")
    print("1. Tambah nama")
    print("2. Hapus nama")
    print("3. Tampilkan semua nama")
    print("4. Keluar")

    menu = input("Pilih menu (1-4): ")
    if menu == "1":
        nama = input("Masukkan nama yang ingin ditambahkan: ")
        daftar_nama.append(nama)
        print(f"Nama '{nama}' berhasil ditambahkan.")

    
    elif menu == "2":
        nama = input("Masukkan nama yang ingin dihapus: ")
        if nama in daftar_nama:
            daftar_nama.remove(nama)
            print(f"Nama '{nama}' berhasil dihapus.")
        else:
            print(f"Nama '{nama}' tidak ditemukan.")

    
    elif menu == "3":
        print("\n--- Daftar Nama ---")
        if len(daftar_nama) == 0:
            print("Belum ada nama.")
        else:
            for i, n in enumerate(daftar_nama, start=1):
                print(f"{i}. {n}")

    
    elif menu == "4":
        print("Program selesai.")
        break

    
    else:
        print("Pilihan tidak valid. Silakan pilih menu 1-4.")