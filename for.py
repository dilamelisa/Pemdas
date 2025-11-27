#perulangan

#i = 50
#for i in range (50, -1, -1):
	#print(f'perulangan ke {i')

harga = 25.000
penjualan = 10
total = 0

for i in range (1,6):
	print(f'hari ke {i}: {penjualan} terjual')
	pendapatan = harga * penjualan
	print('total: ', pendapatan)
	penjualan = penjualan + 2
	
	total = total + pendapatan
	print('pendapatan: ', total)
