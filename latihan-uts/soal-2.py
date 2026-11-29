def validasi_nilai():
    # Fungsi untuk memvalidasi nilai dan menentukan predikat
    nilai = int(input('Masukkan nilai (0-100): '))
    predikat = ''

    # Validasi input untuk memastikan nilai berada dalam rentang 0-100
    if nilai < 0 or nilai > 100:
        print('Error: Nilai tidak valid')
        return
    elif nilai >= 85:
        predikat = 'A'
    elif nilai >= 75:
        predikat = 'B'
    elif nilai >= 60:
        predikat = 'C'
    elif nilai >= 45:
        predikat = 'D'
    else:
        predikat = 'E'

    # Output hasil validasi dan predikat
    print(f'Nilai\t: {nilai}')
    print(f'Predikat: {predikat}')

if __name__ == "__main__":
    validasi_nilai()