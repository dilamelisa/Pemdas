#buahbuahan = ['apple', 'banana', 'cherry']
#buahbuahan.insert(0,'mangga')
#buahbuahan.append('durian')
#pilihan = buahbuahan[0], buahbuahan[3]
#buahbuahan.pop(0)
#buahbuahan[1] = 'blueberry'
#buahbuahan.remove('cherry')
#print(f'buahnya adalah : {buahbuahan}, pilihannya adalah {pilihan})


nilaiMahasiswa = [] 
i = 1

while i <= 5:
    nilai = int(input(f"Masukkan nilai mahasiswa ke-{i}: "))
    nilaiMahasiswa.append(nilai)
    i += 1

i = 0
while i < len(nilaiMahasiswa):
    if nilaiMahasiswa[i] < 60:
        print(f"Mahasiswa ke-{i+1} tidak lulus")
    elif nilaiMahasiswa[i] == 60:
        print(f"Mahasiswa ke-{i+1} pas batas lulus")
    else:
        print(f"Mahasiswa ke-{i+1} lulus")
    i += 1

# hitung rata-rata nilai
total = 0
i = 0
while i < len(nilaiMahasiswa):
    total += nilaiMahasiswa[i]
    i += 1

ratarata = total / len(nilaiMahasiswa)
print(f"Rata-rata nilai mahasiswa adalah: {ratarata}")



