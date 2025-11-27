import turtle

# Mengatur layar
screen = turtle.Screen()
screen.bgcolor("white")  # Latar belakang putih

# Membuat objek turtle
pen = turtle.Turtle()
pen.shape("turtle")  # Mengganti bentuk kursor menjadi kura-kura

# Menggambar bentuk belah ketupat
pen.fillcolor("black")  # Mengatur warna pengisi menjadi hitam
pen.begin_fill()  # Memulai pengisian warna

# Memindahkan turtle ke posisi tengah dan memutar 45 derajat
pen.penup()  # Mengangkat pena agar tidak menggambar saat bergerak
pen.goto(0, -60)  # Memindahkan turtle ke posisi tengah
pen.pendown()  # Menurunkan pena untuk menggambar
pen.setheading(140)  # Mengatur arah turtle ke 45 derajat

# Menggambar belah ketupat
for _ in range(4):
    pen.forward(100)  # Menggerakkan turtle maju 100 unit
    pen.right(90)     # Memutar turtle ke kanan 90 derajat

pen.end_fill()  # Mengakhiri pengisian warna

# Menggambar lingkaran di tengah belah ketupat
pen.penup()  # Mengangkat pena agar tidak menggambar saat bergerak
pen.goto(25, 50)  # Memindahkan turtle ke posisi tengah untuk lingkaran
pen.pendown()  # Menurunkan pena untuk menggambar
pen.fillcolor("white")  # Mengatur warna pengisi lingkaran menjadi putih
pen.begin_fill()  # Memulai pengisian warna lingkaran
pen.circle(50)  # Menggambar lingkaran dengan jari-jari 20
pen.end_fill()  # Mengakhiri pengisian warna lingkaran

# Menggambar segitiga sama kaki di dalam lingkaran
pen.penup()  # Mengangkat pena agar tidak menggambar saat bergerak
pen.goto(-50, -13)  # Memindahkan turtle ke posisi tengah lingkaran
pen.setheading(0)  # Mengatur arah turtle untuk menggambar segitiga
pen.pendown()  # Menurunkan pena untuk menggambar
pen.fillcolor("black")  # Mengatur warna pengisi segitiga menjadi hitam
pen.begin_fill()  # Memulai pengisian warna segitiga

# Menggambar segitiga sama kaki
for _ in range(3):
    pen.forward(85)  # Menggerakkan turtle maju 40 unit
    pen.left(120)    # Memutar turtle ke kiri 120 derajat

pen.end_fill()  # Mengakhiri pengisian warna segitiga

# Menyelesaikan gambar
pen.hideturtle()  # Menyembunyikan turtle
turtle.done()     # Menjaga jendela tetap terbuka