import turtle
import math

# Setup jendela
turtle.title("Line Primitive vs Line Library")
turtle.bgcolor("black")
turtle.setup(width=1000, height=600)
turtle.speed(0)

# Input koordinat
x1, y1 = 320, 213
x2, y2 = 450, 340

# Offset untuk versi kedua
dx = 300  # jarak antar garis versi putpixel dan versi line

# Warna teks
turtle.color("lightgreen")
turtle.penup()

# Menampilkan koordinat di atas
turtle.goto(-450, 250)
turtle.write(f"x1 = {x1}   y1 = {y1}", font=("Courier", 14, "bold"))
turtle.goto(-450, 220)
turtle.write(f"x2 = {x2}   y2 = {y2}", font=("Courier", 14, "bold"))

# ===== Versi PUTPIXEL =====
# Hitung gradien dan konstanta
m = (y2 - y1) / (x2 - x1)
b = y1 - m * x1

# Gambar garis manual (putpixel)
turtle.color("yellow")
for x in range(x1, x2 + 1):
    y = round(m * x + b)
    # posisi dikurang setengah lebar/tinggi agar terpusat
    turtle.goto(x - 500, y - 300)
    turtle.dot(2, "yellow")

# Label titik A dan B
turtle.color("white")
turtle.goto(x1 - 500, y1 - 300)
turtle.write(f"A({x1},{y1})", font=("Arial", 10, "bold"))
turtle.goto(x2 - 500, y2 - 300)
turtle.write(f"B({x2},{y2})", font=("Arial", 10, "bold"))

# Label versi
turtle.goto(x1 - 550, y1 - 350)
turtle.write('versi : "putpixel"', font=("Arial", 12, "bold"))

# ===== Versi LINE =====
# Gambar garis langsung (library)
turtle.color("lightgreen")
turtle.penup()
turtle.goto(x1 + dx - 500, y1 - 300)
turtle.pendown()
turtle.goto(x2 + dx - 500, y2 - 300)
turtle.penup()

# Label titik A' dan B'
turtle.color("white")
turtle.goto(x1 + dx - 500, y1 - 300)
turtle.write(f"A'({x1 + dx},{y1})", font=("Arial", 10, "bold"))
turtle.goto(x2 + dx - 500, y2 - 300)
turtle.write(f"B'({x2 + dx},{y2})", font=("Arial", 10, "bold"))

# Label versi line
turtle.goto(x1 + dx - 550, y1 - 350)
turtle.write('versi : "line"', font=("Arial", 12, "bold"))

# Selesai
turtle.hideturtle()
turtle.done()