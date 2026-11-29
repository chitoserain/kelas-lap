# Input Jari-jari
r = float(input('Masukkan jari-jari lingkaran: '))

# Deklarasi nilai pi
pi = 3.14
# pi = 22 / 7

# Hitung luas dan keliling lingkaran
# luas = pi * r * r
luas = pi * (r**2)
keliling = pi * (2 * r)

# Print hasil luas dan keliling lingkaran
print(f'\nLuas lingkaran\t\t: {luas}')
print(f'Keliling lingkaran\t: {keliling}')