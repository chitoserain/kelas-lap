def quick_sort_desc(pangan):
    if len(pangan) <= 1:
        return pangan

    pivot = pangan[len(pangan) // 2]['harga']

    kiri = [p for p in pangan if p['harga'] > pivot]
    tengah = [p for p in pangan if p['harga'] == pivot]
    kanan = [p for p in pangan if p['harga'] < pivot]

    return quick_sort_desc(kiri) + tengah + quick_sort_desc(kanan)

def main():
    daftar_pangan = []

    print('=== INPUT DATA PANGAN ===')

    try:
        jumlah = int(input('Masukkan jumlah pangan: '))

        for i in range(jumlah):
            print(f'\nData Pangan ke-{i + 1}: ')

            nama = input('Nama Pangan\t: ')
            harga = int(input('Harga\t\t: '))
            daftar_pangan.append({
                'nama': nama,
                'harga': harga
            })

        if not daftar_pangan:
            print('\nTidak ada data')

            return

        pangan_terurut = quick_sort_desc(daftar_pangan)

        print('\n=== DATA PANGAN ===')

        for i, p in enumerate(pangan_terurut):
            print(f'No. {i + 1}: {p['nama']} - Rp{p['harga']}')

    except ValueError:
        print('\nError: Jumlah pangan dan harga harus berupa angka bulat')

if __name__ == '__main__':
    main()