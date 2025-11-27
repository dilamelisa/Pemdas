namaBarang1 = input('Nama Barang : ')
harga1 = float(input('Harga : '))
jumlahBarang1 = int(input('Jumlah : '))
Total1 = harga1 * jumlahBarang1
print ('Total :', Total1)

namaBarang2 = input('Nama Barang : ')
harga2 = float(input('Harga : '))
jumlahBarang2 = int(input('Jumlah : '))
Total2 = harga2 * jumlahBarang2
print ('Total :', Total2)

namaBarang3 = input('Nama Barang : ')
harga3 = float(input('Harga : '))
jumlahBarang3 = int(input('Jumlah : '))
Total3 = harga3 * jumlahBarang3
print ('Total :', Total3)

TotalHarga = Total1 + Total2 + Total3 
print ('Total Harga :', TotalHarga)

bayar = float(input('Uang : Rp'))
kembalian = bayar - TotalHarga
print ('Kembalian :', kembalian)





