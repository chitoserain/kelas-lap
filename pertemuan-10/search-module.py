def cari_kata(teks, kata_dicari):
    daftar_kata = teks.lower().split()
    target = kata_dicari.lower()

    for i in range(len(daftar_kata)):
        kata_bersih = daftar_kata[i].strip('.,!?;:"()[]{}')

        if kata_bersih == target:
            return True, i + 1

    return False, None

def main():
    paragraf = input("Masukkan kalimat atau paragraf: ").strip()

    if not paragraf:
        print('Teks kosong, Program dihentikan.')

        return

    while True:
        kata = input('\nMasukkan kata yang ingin dicari (atau ketik "keluar" untuk berhenti): ').strip()

        if kata.lower() == 'keluar':
            print('Program selesai.')

            break

        ditemukan, urutan = cari_kata(paragraf, kata)

        if ditemukan:
            print(f'Kata "{kata}" ditemukan pada urutan kata ke-{urutan}.')
        else:
            print(f'Kata "{kata}" tidak ditemukan.')

if __name__ == '__main__':
    main()