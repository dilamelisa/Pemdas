nama = input('Nama :')
umur = int(input('Umur :'))
status = input('Status :')

a = 'Semoga Samawa dan semoga segera memiliki keturunan' if status == 'Menikah' and umur >= 20 else 'Segeralah Menikah'

print(a)
