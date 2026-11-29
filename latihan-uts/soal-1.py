def konversi_waktu():
    try:
        # Input dari pengguna
        total_detik = int(input("Masukkan total detik: "))
    except ValueError:
        # Jika input bukan angka bulat, tampilkan pesan kesalahan
        print("Input harus berupa angka bulat.")
        return

    # Validasi input untuk memastikan angka bulat positif
    if total_detik < 0:
        print("Input harus berupa angka bulat positif.")
        return

    # Proses konversi
    jam = total_detik // 3600
    sisa_detik = total_detik % 3600

    menit = sisa_detik // 60
    detik = sisa_detik % 60

    # Output hasil konversi
    print(f"{jam} Jam, {menit} Menit, {detik} Detik")

if __name__ == "__main__":
    konversi_waktu()