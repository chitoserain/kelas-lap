# Break
angka_list = [1, 3, 5, 7, 9]

for angka in angka_list:
    print(f'Mengecek angka: {angka}')

    if angka == 5:
        print('Angka 5 ditemukan!')
        print('Menghentikan program.')

        break

# Continue
for i in range(1, 11):
    if i % 2 == 0:
        continue

    print(f'Angka Ganjil: {i}')