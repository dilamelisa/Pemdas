i = 0
while i < 3:
	nama = input('Nama: ')
	sistolik = int(input('tekanan darah sistolik (mmHg):'))
	diastolik = int(input('tekanan darah diastolik (mmHg):'))
	denyutNadi = int(input('Denyut nadi (bpm):'))
	print('Hasil pemeriksaan atas nama: ', nama)

	if sistolik > 180 or diastolik > 120:
		print('segera mencari bantuan medis karena ini merupakan krisis hipertensi')
	elif sistolik > 140 or diastolik > 90:
		print('konsultasilah dengan dokter mengenai hipertensi')
	elif 120 <= sistolik <= 139 or 80 <= diastolik <= 89:
		print('anda berada dalam kategori prehipertensi')
	else: #sistolik < 120 or diastolik < 80:
		print('tekanan darah anda normal')	
 
	if denyutNadi > 100:
		print('periksa kondisi kesehatan jantung')
	elif denyutNadi < 60:
		print('periksa apakah ada gejala lain yang mengiringi bradikardia')
	else: #nadi > 60 and nadi < 100
		print('denyut nadi anda normal')

	i+=1
