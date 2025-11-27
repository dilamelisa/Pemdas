#kalo ada q sma velue itu namanya dictinary
#kalo cuman q atau value aja itu namanya set

#print semua nama anak pakai for
#hanya nilai mtk murid 2 78
#print nama murid3 charlie aja
#pilih semua mtk jika kurang dri 80 maka tidak lulus

nilai_murid = {
    'murid1': {
        'nama': 'Alice',
        'usia': 20,
        'nilai': {
            'matematika': 88,
            'sains': 92,
            'bahasa_inggris': 85
        }
    },
    'murid2': {
        'nama': 'Bob',
        'usia': 22,
        'nilai': {
            'matematika': 78,
            'sains': 85,
            'bahasa_inggris': 80
        }
    },
    'murid3': {
        'nama': 'Charlie',
        'usia': 21,
        'nilai': {
            'matematika': 95,
            'sains': 90,
            'bahasa_inggris': 92
        }
    }
}

#no 1
print("=== NO 1 Nama-nama Siswa ===")
for murid in nilai_murid:
    print('nama:', nilai_murid[murid]['nama'])

#no 2
print("=== No 2 nilai murid 2 ====")
print("Nilai matematika:", nilai_murid['murid2']['nilai']['matematika'])

#no3
print("=== No 3 nama murid 3 ===")
print("Nama:", nilai_murid['murid3']['nama'])

#no4
print("=== nilai mtk < 80 ===")
for murid in nilai_murid: 
    nama = nilai_murid[murid]['nama']
    nilai_mtk = nilai_murid[murid]['nilai']['matematika']

    if nilai_mtk < 80:
        status = "Tidak Lulus maka harus belajar lebih giat lagii"
    else:
        status = "Lulus"

    print(f"{nama} : Nilai Matematika: {nilai_mtk} maka {status}")
