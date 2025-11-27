hari = input('Hari ini adalah:')

match hari:
	case'Senin':
		print('hari Senin adalah mata kuliah IMK') 
	case'Selasa':
		print('hari Senin adalah mata kuliah RPL') 
	case'Rabu':
		print('hari Senin adalah mata kuliah Pemdas') 
	case'Kamis':
		print('hari Senin adalah mata kuliah Pemweb') 
	case'Jumat':
		print('hari Senin adalah mata kuliah So') 
	case'Sabtu' | 'minggu':
		print('waktu untuk santaiii') 
	case _:
		print('gk punya hari kah?') 
