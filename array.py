#nomor 1
print('===== soal no 1 =====')
teman = ['bunga','feli','nandia']
print(teman[0], teman[2])

#nomor2 
print('===== soal no 2 =====')
angka = [10,20,30,40,50]
jumlah = (angka[2] + angka[3] + angka[4])
print(angka[2],angka[3],angka[4])
print('jumlah',jumlah)

#nomor 3
print('===== soal no 3 =====')
kuadrat = [1,2,3,4,5]
kuadrat = [x**2 for x in range (1,6)]
print(kuadrat)

#nomor 4
print('===== soal no 4 =====')
siswa = [
	['dila', [80,90,96]],
	['bunga', [81,90,97]],
	['nandia', [78,94,85]]
]

#rata-rata nilai siswa
RataRataSiswa = []

for data in siswa:
    nama = data[0]
    nilai = data[1]
    rata = sum(nilai) / len(nilai)
    RataRataSiswa.append([nama, rata])
    print(f"{nama}: {rata}")



