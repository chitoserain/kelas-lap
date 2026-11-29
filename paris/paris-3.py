def kelola_nilai_mahasiswa():
    mahasiswa = []
    while True:
        try:
            nama = input("Masukkan Nama Mahasiswa/Ketik Selesai: ")
            if nama.lower() == "selesai":
                break
            nilai = int(input("Masukkan Nilai: "))
            if nilai < 0 or nilai > 100:
                print("Nilai harus antara 0 - 100")
                continue
            mahasiswa.append({
                "nama" : nama,
                "nilai": nilai,
            })
            print(f"Data mahasiswa Nama:{nama}, dengan nilai:{nilai} telah ditambahkan")
            print("\n"+"=" * 40,)
            for data in mahasiswa:
                print(f"Nama: {data['nama']}, Nilai: {data['nilai']}")
            print('=' * 40)
        except ValueError:
            print("Masukkin data dengan tepat dan benar")
            print("\n"+"=" * 40)
            for data in mahasiswa:
                print(f"Nama: {data['nama']}, Nilai: {data['nilai']}")
            print('=' * 40)
    total = sum(data["nilai"] for data in mahasiswa)
    jumlah_mahasiswa = len(mahasiswa)
    if jumlah_mahasiswa > 0:
        rata_rata = total / jumlah_mahasiswa
        print(f"Nilai Rata Rata Mahasiswa adalah {rata_rata}")
        nilai_terbesar = max(data["nilai"] for data in mahasiswa)
        for data in mahasiswa:
            if data["nilai"] == nilai_terbesar:
                print(f"Nilai Terbesar di dapatkan oleh {data['nama']} dengan nilai {nilai_terbesar}")
        nilai_terendah = min(data["nilai"] for data in mahasiswa)
        for data in mahasiswa:
            if data["nilai"] == nilai_terendah:
                print(f"Nilai Terendah di dapatkan oleh {data['nama']} dengan nilai {nilai_terendah}")
    else:
        print("Belum ada data mahasiswa")

kelola_nilai_mahasiswa()