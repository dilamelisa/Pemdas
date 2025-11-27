#nama = input('nama: ')
#nilai = int(input('nilai: '))

total = 0
for i in range (5):
	nama = input('nama: ')
	nilai = int(input('nilai: '))
	total += nilai  #total = total + nilai
	print('total: ',total)	

rataRata = total / 5

if rataRata <= 60:
	print('tidak lulus')
else:
	print('lulus')
