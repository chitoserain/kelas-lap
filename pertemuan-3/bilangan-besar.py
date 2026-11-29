# Deklarasi dan input 2 bilangan
a = int(input('Masukkan bilangan pertama\t: '))
b = int(input('Masukkan bilangan kedua\t\t: '))

if (a > b):
    print(f'\nBilangan pertama ({a}) lebih besar dari bilangan kedua ({b})')
    print(f'Bilangan terbesar: {a}')
else: 
    print(f'\nBilangan pertama ({a}) lebih kecil dari bilangan kedua ({b})')
    print(f'Bilangan terbesar: {b}')