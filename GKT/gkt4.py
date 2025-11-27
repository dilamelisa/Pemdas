import turtle

# Inisialisasi layar
screen = turtle.Screen()
screen.title("Program Fill Inbox - Versi Python")
screen.bgcolor("black")

# Siapkan pena (pen)
pen = turtle.Turtle()
pen.speed(0)
pen.pensize(2)
pen.color("yellow", "yellow")  # warna garis dan isi

# ------ Proses menggambar persegi panjang -------
# Koordinat batas kotak
x1, y1 = 0, 100
x2, y2 = 200, 200  # disesuaikan seperti GetMaxX div 3, GetMaxY div 3

# Gambar persegi panjang
pen.penup()
pen.goto(x1, y1)
pen.pendown()
pen.begin_fill()
for _ in range(2):
    pen.forward(x2 - x1)
    pen.left(90)
    pen.forward(y2 - y1)
    pen.left(90)
pen.end_fill()

# Gaya isian miring (slashfill) sederhana dengan garis-garis diagonal
pen.color("black")
pen.width(1)
pen.penup()
pen.goto(x1, y1)
pen.setheading(45)
pen.pendown()

for i in range(0, (x2 - x1) + (y2 - y1), 10):
    pen.penup()
    pen.goto(x1 - i, y1)
    pen.pendown()
    pen.forward(300)

# ------ Proses penulisan teks ------
pen.penup()
pen.goto(-250, -150)
pen.color("yellow")
pen.write("************* Hasil uji coba program *************", font=("Arial", 14, "bold"))
pen.goto(-250, -180)
pen.write("Silakan tekan ENTER untuk keluar", font=("Arial", 12, "normal"))

# ------ Tunggu sampai pengguna menutup ------
input("Tekan ENTER untuk keluar...")
turtle.bye()
