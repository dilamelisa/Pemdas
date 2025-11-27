UserName = 'itenas'
Password = '123'

i = 1

while i <= 3:
    user = input('Masukkan username: ')
    pw = input('Masukkan password: ')

    if user == UserName and pw == Password:
        print('Login berhasil!')
        break
    else:
        print('Username atau password salah!')
        i = i + 1

if i > 3:
    print('Akun Anda terblokir.')
