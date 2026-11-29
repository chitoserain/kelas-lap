def hitung_belanja():
    print('=' * 40)
    print('KALKULATOR DISKON BELANJA')
    print('=' * 40)

    try:
        total = float(input('Masukkan total belanja (Rp): '))

        if total > 500000:
            diskon_persen = 20
        elif total > 250000:
            diskon_persen = 10
        elif total > 100000:
            diskon_persen = 5
        else:
            diskon_persen = 0

        nominal_diskon = total * (diskon_persen / 100)
        total_bayar = total - nominal_diskon

        print('=' * 40)
        print(f'Total Belanja: Rp{total:,.2f}')
        print(f'Diskon ({diskon_persen}%): Rp{nominal_diskon:,.2f}')
        print(f'Total Dibayar: Rp{total_bayar:,.2f}')

    except ValueError:
        print('Error: Masukkan angka yang valid!')

if __name__ == '__main__':
    hitung_belanja()