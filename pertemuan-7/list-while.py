data_list = ['Apel', 'Mangga', 'Pisang']

while True:
    print('=' * 40)

    print(f'ISI LIST SAAT INI: {data_list}')

    print('=' * 40)

    print('Pilih Operasi List: \n1. Append\n2. Insert\n3. Remove\n4. Pop\n5. Ubah\n6. Keluar')

    pilihan = int(input('Masukkan pilihan Anda (1-6): '))

    print('=' * 40)

    match pilihan:
        case 1:
            item_baru = input('Masukkan nama item yang ingin ditambahkan: ')

            data_list.append(item_baru)

            print(f"Sukses! '{item_baru}' telah ditambahkan")
        case 2:
            item_cari = input('Masukkan nama item yang ingin ditambahkan: ')

            try:
                posisi = data_list.index(item_cari)

                print(f"Item '{item_cari}' ditemukan pada index ke-{posisi}")

            except ValueError:
                print(f"Error: '{item_cari}' tidak ditemukan di dalam list")
        case 3:
            item_hapus = input('Masukkan nama item yang ingin dihapus: ')

            try: 
                data_list.remove(item_hapus)

                print(f"Sukses! '{item_hapus}' telah dihapus")
            except ValueError:
                print(f"Error: '{item_hapus}' tidak ada di dalam list")
        case 4:
            idx_hapus = int(input('Masukkan nama item yang ingin dihapus: '))

            try:
                item_terhapus = data_list.pop(idx_hapus)

                print(f"Sukses! '{item_terhapus}' pada index {idx_hapus} telah dihapus")
            except ValueError:
                print(f"Error: '{item_cari}' tidak ada di dalam list")
        case 5:
            idx_ubah = int(input('Masukkan nama item yang ingin diubah: '))

            try:
                if idx_ubah < 0 or idx_ubah >= len(data_list):
                    print("Error: Index berada di luar batas list")

                else:
                    item_lama = data_list[idx_ubah]
                    
                    nilai_baru = input(f'Masukkan nilai baru untuk mengganti {item_lama}: ')

                    data_list[idx_ubah] = nilai_baru

                    print(f"Sukses! '{idx_ubah}' dari '{item_lama}' menjadi '{item_baru}'")
            except ValueError:
                print(f"Error: '{item_cari}' tidak ada di dalam list")
        case 6:
            print('Keluar dari program. Terima kasih')

            break
        case _:
            print('Pilihan tidak valid. Silakan pilih angka dari 1-6')