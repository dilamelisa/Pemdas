

	
harga = 8.000
penjualan = 30
total = 0

for i in range (1,7):
	print(f'hari ke {i}: {penjualan} terjual')
	pendapatan = harga * penjualan
	print('total: ', pendapatan)
	penjualan = penjualan + 4
	
	total = total + pendapatan
	print('pendapatan: ', total)
