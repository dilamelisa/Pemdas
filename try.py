#try-except

berat = 70
tinggi = 0

try:
	bmi = berat / (tinggi ** 2)
	print(f'indeks massa tubuh (BMI): {bmi:.2f}')
except ZeroDivisionError:
	print('kesalahan tinggi badan tidak boleh nol')	
except Exception as e:
	print('kterjadi kesalahan', e)	