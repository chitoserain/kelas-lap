# Kondisi 1: Percabangan IF
if 5 > 3:
    print('Benar')

# Kondisi 2: Percabangan IF ELSE
if 5 > 3:
    print('Benar') # blok pertama nilai True
else:
    print('Salah') # blok kedua nilai False

# Kondisi 3: Percabangan IF-ELIF-ELSE
nilai = 85

if nilai >= 85:
    grade = 'A'
elif nilai >= 70:
    grade = 'B'
else:
    grade = 'C'

print(f'Nilai: {nilai}')
print(f'Grade: {grade}')

# Kondisi 4: Percabangan Bersarang (nested IF)
username = 'admin'
password = 'password'

if username == 'admin':
    print('Username ditemukan.')

    if password == 'password':
        print('Login berhasil. Selamat datang Admin!')
    else: 
        print('Password salah!')
else:
    print('Username tidak terdaftar.')