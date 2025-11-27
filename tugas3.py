usia = int(input('Usia : '))
jenisKelamin = input('Gender (L/P): ')
tingkatAktivitas = input('Tingkat aktivitas (sedentari/ringan/sedang/berat/atlet): ')
kondisiKesehatan = input('Kondisi kesehatan khusus (tidak ada/hamil/menyusui/demam/infeksi/penyakit ginjal/penyakit jantung): ')

if usia < 3:
    print('Masih diberi ASI')
    exit() #berhenti proses
elif usia > 3 and usia < 18:
    if jenisKelamin == 'L':
        RekomendasiAsupanAir = 1.6
    else:
        RekomendasiAsupanAir = 1.4
elif usia > 18 and usia < 64:
    if jenisKelamin == 'L':
        RekomendasiAsupanAir = 2.5
    else:
        RekomendasiAsupanAir = 2.0
elif usia > 64:
    if jenisKelamin == 'L':
        RekomendasiAsupanAir = 2.0
    else:
        RekomendasiAsupanAir = 1.8

print('Rekomendasi dasar asupan air:', RekomendasiAsupanAir, 'liter')


if tingkatAktivitas == 'sedentari':
    tambahanAsupanAir = 0.0
    print('Jarang olahraga, mulailah untuk bergerak!')
elif tingkatAktivitas == 'ringan':
    tambahanAsupanAir = 0.3
elif tingkatAktivitas == 'sedang':
    tambahanAsupanAir = 0.5
elif tingkatAktivitas == 'berat':
    tambahanAsupanAir = 0.8
elif tingkatAktivitas == 'atlet':
    tambahanAsupanAir = 1.0

print('Tambahan Asupan Air (aktivitas):', tambahanAsupanAir, 'liter')


if kondisiKesehatan == 'tidak ada':
    tambahanAsupanAir2 = 0.0
elif kondisiKesehatan == 'hamil':
	tambahanAsupanAir2 = 0.5 
elif kondisiKesehatan == 'menyusui':
	tambahanAsupanAir2 = 0.5 
elif kondisiKesehatan == 'demam':
	tambahanAsupanAir2 = 0.7
elif kondisiKesehatan == 'infeksi':
	tambahanAsupanAir2 = 0.7 
elif kondisiKesehatan == 'penyakit ginjal':
	tambahanAsupanAir2 = -0.3 
elif kondisiKesehatan == 'penyakit jantung':
	tambahanAsupanAir2 = -0.2 

print('Tambahan Asupan Air :', tambahanAsupanAir2, 'liter')

total = RekomendasiAsupanAir + tambahanAsupanAir + tambahanAsupanAir2
print('\nTotal rekomendasi kebutuhan air:',total, 'liter per hari')