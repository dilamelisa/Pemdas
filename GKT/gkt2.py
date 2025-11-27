import turtle
import math

# Inisialisasi layar
screen = turtle.Screen()
screen.title("Circle Primitive - Versi Python")
screen.bgcolor("black")

# Siapkan pena
pen = turtle.Turtle()
pen.color("yellow")
pen.speed(0)
pen.hideturtle()

# Hitung jari-jari seperti Pascal: jari2 := getMaxY div 4
height = screen.window_height()
width = screen.window_width()
radius = height // 4

# Titik tengah (x, y)
center_x = -width // 4
center_y = 0

# Gambar lingkaran dengan cara manual (menghitung titik-titik)
for theta in range(1, 361):
    x = int(radius * math.cos(math.radians(theta)))
    y = int(radius * math.sin(math.radians(theta)))
    pen.penup()
    pen.goto(center_x + x, center_y + y)
    pen.pendown()
    pen.dot(2, "yellow")  # mengganti putpixel

# Tampilkan teks hasil
pen.penup()
pen.goto(-width // 4, -radius - 40)
pen.color("lightgreen")
pen.write("******** Hasil uji coba program ********", align="left", font=("Arial", 14, "bold"))
pen.goto(-width // 4, -radius - 70)
pen.write(f"x_pix = {x}", align="left", font=("Arial", 12, "normal"))
pen.goto(-width // 4, -radius - 90)
pen.write(f"y_pix = {y}", align="left", font=("Arial", 12, "normal"))
pen.goto(-width // 4, -radius - 120)
pen.write("Silakan tekan ENTER untuk keluar", align="left", font=("Arial", 12, "normal"))

# Tunggu sampai jendela ditutup
turtle.done()
