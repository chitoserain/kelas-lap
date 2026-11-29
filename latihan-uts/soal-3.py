def program_belanja():
    # Membuat list untuk menyimpan data
    daftar_barang = []
    daftar_harga = []

    # Perulangan input barang
    while True:
        nama = input("Masukkan nama barang (ketik 'stop' untuk selesai): ")

        # Mengecek apakah pengguna ingin berhenti
        if nama.lower() == "stop":
            break   

        harga = int(input("Masukkan harga barang: "))

        # Menyimpan data ke dalam list
        daftar_barang.append(nama)
        daftar_harga.append(harga)

    # Menampilkan daftar belanja
    print("\n===== DAFTAR BELANJA =====")
    print(f"{'No':<5} {'Nama Barang':<20} {'Harga':>12}")
    print("-" * 40)

    total = 0

    for i in range(len(daftar_barang)):
        print(f"{i+1:<5} {daftar_barang[i]:<20} Rp{daftar_harga[i]:>10,}")
        total += daftar_harga[i]

    print("-" * 40)
    print(f"{'Total Pengeluaran':<26} Rp{total:>10,}")

    # Mencari barang paling mahal
    if len(daftar_harga) > 0:
        index_mahal = daftar_harga.index(max(daftar_harga))

        print("\n===== BARANG TERMAHAL =====")
        print(f"Nama Barang : {daftar_barang[index_mahal]}")
        print(f"Harga       : Rp{daftar_harga[index_mahal]:,}")
    else:
        print("\nTidak ada barang yang dimasukkan.")

if __name__ == "__main__":
    program_belanja()