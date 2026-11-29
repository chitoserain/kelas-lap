# Cek bilangan ganjil/genap

def cek_bilangan():
    print('=' * 40)
    print('CEK BILANGAN GANJIL / GENAP')
    print('=' * 40)

    try:
        angka = int(input('Masukkan bilangan bulat: '))

        if angka % 2 == 0:
            print(f'{angka} adalah bilangan GENAP')
        else:
            print(f'{angka} adalah bilangan GANJIL')
    except ValueError:
        print('Error: Masukkan bilangan bulat yang valid')

if __name__ == '__main__':
    cek_bilangan()