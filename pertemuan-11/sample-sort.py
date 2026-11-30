def quick_sort_desc(pemain):
    if len(pemain) <= 1:
        return pemain

    pivot = pemain[len(pemain) // 2]['skor']

    kiri = [p for p in pemain if p['skor'] > pivot]
    tengah = [p for p in pemain if p['skor'] == pivot]
    kanan = [p for p in pemain if p['skor'] < pivot]

    return quick_sort_desc(kiri) + tengah + quick_sort_desc(kanan)

def main():
    daftar_pemain = []

    print('=== INPUT DATA LEADERBOARD GAME ===')

    try:
        jumlah = int(input('Masukkan jumlah pemain: '))

        for i in range(jumlah):
            print(f'\nData Pemain ke-{i + 1}: ')

            nama = input('Nama Pemain\t: ')
            skor = int(input('Skor\t\t: '))
            daftar_pemain.append({
                'nama': nama,
                'skor': skor
            })

        if not daftar_pemain:
            print('\nTidak ada data')

            return

        pemain_terurut = quick_sort_desc(daftar_pemain)

        print('\n=== LEADERBOARD GAME ===')

        for i, p in enumerate(pemain_terurut):
            print(f'Peringkat {i + 1}: {p['nama']} - {p['skor']} Poin')

    except ValueError:
        print('\nError: Jumlah pemain dan skor harus berupa angka bulat')

if __name__ == '__main__':
    main()