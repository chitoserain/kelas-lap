def cari_barang(rak, barang_dicari):
    langkah = 0

    for i in range(len(rak)):
        langkah += 1

        if rak[i].lower() == barang_dicari.lower():
            return i, langkah

    return -1, langkah

def main():
    input_gudang = input('Masukkan daftar barang di gudang (pisahkan dengan koma): ')

    gudang = [item.strip() for item in input_gudang.split(',') if item.strip()]

    if not gudang:
        print('Gudang kosong. Tidak ada barang yang dimasukkan.')

        return

    print(f'\nDaftar barang tersimpan: {gudang}')

    while True:
        barang = input('\nMasukkan nama barang yang ingin dicari (atau ketik "keluar" untuk berhenti): ')

        if barang.lower() == 'keluar':
            print('Pencarian dihentikan.')

            break

        indeks, total_langkah = cari_barang(gudang, barang)

        if indeks != -1:
            print(f'Barang {barang} ditemukan di rak ke-{indeks + 1}.')
            print(f'Pengecekan: {total_langkah} kali.')
        else:
            print(f'Barang {barang} tidak ditemukan (dicek {total_langkah} kali).')

if __name__ == '__main__':
    main()