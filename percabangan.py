print('===== Rekomendasi Asupan Air =====')
usia = int(input('Usia :'))
jenisKelamin = input('Gender L/P:')

if usia < 18:
	print('Laki-Laki: 1.6 Liter')
elif usia < 18:
	print('Perempuan: 1.4 Liter')
elif usia > 18 and usia < 64:
	print('Laki-Laki: 2.5 Liter')
elif usia > 18 and usia < 64:
	print('Perempuan: 2.0 Liter')
elif usia >= 64:
	print('Laki-Laki: 2.0 Liter')
elif usia >= 64:
	print('Perempuan: 1.8 Liter')






