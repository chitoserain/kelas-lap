class Mahasiswa:
    def __init__(self, nama, nim, jurusan):
        self.nama = nama
        self.nim = nim
        self.jurusan = jurusan

    def tampilkan_info(self):
        print(f"Nama: {self.nama}")
        print(f"NIM: {self.nim}")
        print(f"Jurusan: {self.jurusan}")

class Kelas:
    def __init__(self):
        self.mahasiswa_list = []

    def tambah_mahasiswa(self, mahasiswa):
        self.mahasiswa_list.append(mahasiswa)

    def cari_mahasiswa_linier(self, nim_dicari):
        '''
        Fungsi Linier Search yang mengecek kecocokan NIM mahasiswa.
        Dibuat case-insensitive (.lower()) agar tidak sensitif huruf besar/kecil.
        '''

        for indeks, mahasiswa in enumerate(self.mahasiswa_list):
            if mahasiswa.nim.lower() == nim_dicari.lower():
                return indeks, mahasiswa

        return -1, None

    def tampilkan_semua_mahasiswa(self):
        print("=== Daftar Mahasiswa ===")

        if not self.mahasiswa_list:
            print("Tidak ada mahasiswa dalam kelas.")
        else:
            for i, mahasiswa in enumerate(self.mahasiswa_list):
                print(f"Mahasiswa ke-{i + 1}:")

                mahasiswa.tampilkan_info()

                print("-" * 20)

kelas_utama = Kelas()

kelas_utama.tambah_mahasiswa(Mahasiswa("Alice", "12345", "Teknologi Informasi"))
kelas_utama.tambah_mahasiswa(Mahasiswa("Bob", "67890", "Sistem Informasi"))
kelas_utama.tambah_mahasiswa(Mahasiswa("Charlie", "54321", "Teknologi Informasi"))
kelas_utama.tambah_mahasiswa(Mahasiswa("Diana", "98765", "Sistem Informasi"))
kelas_utama.tambah_mahasiswa(Mahasiswa("Eve", "11223", "Teknologi Informasi"))

kelas_utama.tampilkan_semua_mahasiswa()

# Mencari mahasiswa berdasarkan NIM
nim_dicari = input("Masukkan NIM mahasiswa yang dicari: ")

print(f'Mencari mahasiswa dengan NIM: "{nim_dicari}"')

posisi, mahasiswa_ditemukan = kelas_utama.cari_mahasiswa_linier(nim_dicari)

# Output hasil pencarian
if posisi != -1:
    print(f'BERHASIL: Mahasiswa ditemukan di urutan ke-{posisi + 1}!')
    mahasiswa_ditemukan.tampilkan_info()

else:
    print("MAAF: Mahasiswa tidak ditemukan.")