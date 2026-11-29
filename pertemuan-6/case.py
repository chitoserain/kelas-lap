def hitung_total():
    print('=' * 40)
    print('KASIR TOTAL BELANJA')
    print('=' * 40)

    print("Masukkan harga barang (ketik '0' untuk selesai)")

    total = 0
    jumlah_barang = 0

    while True:
        try:
            harga = float(input(f'Harga Barang ke-{jumlah_barang + 1}: Rp '))

            if harga < 0:
                print('Harga tidak boleh negatif')

                continue

            if harga == 0:
                break

            if harga % 2 != 0:
                print('Input bilangan ganjil')
                print('Perhitungan selesai')

                break

            total += harga
            jumlah_barang += 1

            if harga % 2 == 0:
                print('Input bilangan genap')
                print('Lanjut...')

                continue
        except ValueError:
            print('Harap masukkan harga yang valid')

            continue
    print('-' * 20)
    print(f'Jumlah Barang: {jumlah_barang}')
    print(f'Total Belanja: Rp {total:,.2f}')

def input_genap():
    print('Program Cetak Bilangan Genap')
    print('=' * 40)

    while True:
        try:
            angka = int(input(f'\nMasukkan bilangan: '))

            if angka % 2 == 1:
                print(f'{angka} adalah bilangan ganjil.')
                print('Program dihentikan.')

                break

            print(f'{angka} adalah bilangan genap.')
        except ValueError:
            print('Harap masukkan bilangan yang valid')

if __name__ == '__main__':
    # hitung_total()
    input_genap()
    # print('Hello World')