class Buku:
    def __init__(self, id_buku, judul, penulis, kategori):
        self.id_buku = id_buku
        self.judul = judul
        self.penulis = penulis
        self.kategori = kategori

    def tampilkan_info(self):
        return f'[{self.id_buku}] {self.judul} - {self.penulis} ({self.kategori})'

class RakPerpustakaan:
    def __init__(self):
        self.koleksi = []

    def tambah_buku(self, buku):
        self.koleksi.append(buku)

    def cari_buku_linier(self, judul_dicari):
        '''
        Fungsi Linier Search yang mengecek kecocokan judul buku.
        Dibuat case-insensitive (.lower()) agar tidak sensitif huruf besar/kecil.
        '''

        for indeks, buku in enumerate(self.koleksi):
            if buku.judul.lower() == judul_dicari.lower():
                return indeks, buku

        return -1, None

    def tampilkan_semua_buku(self):
        print('=== Daftar Isi Rak Perpustakaan ===')

        if not self.koleksi:
            print('Rak Kosong')

            for i, buku in enumerate(self.koleksi):
                print(f'Urutan {i + 1}: {buku.tampilkan_info()}')

            print('=' * 40)

rak_utama = RakPerpustakaan()

rak_utama.tambah_buku(Buku(1, 'Pemrograman Python', 'John Doe', 'Teknologi'))
rak_utama.tambah_buku(Buku(2, 'Belajar Data Science', 'Jane Smith', 'Data Science'))
rak_utama.tambah_buku(Buku(3, 'Algoritma dan Struktur Data', 'Alice Johnson', 'Teknologi'))
rak_utama.tambah_buku(Buku(4, 'Pemrograman Web', 'Bob Brown', 'Teknologi'))
rak_utama.tambah_buku(Buku(5, 'Machine Learning untuk Pemula', 'Charlie Davis', 'Data Science'))
rak_utama.tambah_buku(Buku(6, 'Pemrograman Java', 'Diana Evans', 'Teknologi'))
rak_utama.tambah_buku(Buku(7, 'Belajar SQL', 'Eve Foster', 'Database'))
rak_utama.tambah_buku(Buku(8, 'Pemrograman C++', 'Frank Green', 'Teknologi'))
rak_utama.tambah_buku(Buku(9, 'Data Mining', 'Grace Harris', 'Data Science'))
rak_utama.tambah_buku(Buku(10, 'Pemrograman JavaScript', 'Hannah Johnson', 'Teknologi'))

rak_utama.tampilkan_semua_buku()

# Mencari buku berdasarkan judul
judul_dicari = input('Masukkan judul buku yang dicari: ')

print(f'Mencari buku dengan judul: "{judul_dicari}"')

posisi, buku_ditemukan = rak_utama.cari_buku_linier(judul_dicari)

# Output hasil pencarian
if posisi != -1:
    print(f'BERHASIL: Buku ditemukan di urutan ke-{posisi + 1}!')
    print(f'Detail: {buku_ditemukan.tampilkan_info()}')

else: 
    print(f'GAGAL: Buku "{judul_dicari}" tidak ditemukan di rak')

