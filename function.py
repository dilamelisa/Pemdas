def coba_percabangan(a, b):
    if a > b:
        print("hitungin dong")
        hasil = a * b
    else:
        print("tidak bisa dihitung")
        hasil = "gaada"
    return hasil

def perulangan(a=5):
    i = 3
    while i < a:
        print(f"angkanya adalah {i}")
        i += 1
    return i - 1  # biar hasil akhirnya 7, bukan 8

cobain_terus = perulangan(8)
print(f"hasil function {cobain_terus}")


#function memnggunakan def

#def nama_fungsi(argumen) #parameter

def hitung_luas(p, l): #def hitung_luas(p,1=0,t)
	luas = p * l
	return luas #pengembalian sebuah nilai ke bagian kode yg memanggilnya

luas1 = hitung_luas(10, 2) 
luas2 = hitung_luas(11, 1)

#maka harus di panggil dahulu
#cara mangginya si nama fungsinya
#(10,2) menggantikan si rumus (p,l) akan menggantikan secara berurutan
#kalo manggil jdi tinggal di ubah si parameternya saja 

print = (f'luas persegi panjang ke 1: {luas1}\nSedangkan persegi panjang ke 2: {luas2}')