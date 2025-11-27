import pygame

# ===============================
# Inisialisasi Layar
# ===============================
pygame.init()
pygame.font.init()

LEBAR, TINGGI = 800, 400
LAYAR = pygame.display.set_mode((LEBAR, TINGGI))
pygame.display.set_caption("Perbandingan 4 Jenis Garis - Dila Amelisa Sapitri")
LAYAR.fill((255, 255, 255))
FONT = pygame.font.SysFont("Arial", 16)

# ===============================
# Fungsi Menggambar Garis
# ===============================
def putpixel(x, y, color):
    """Meniru fungsi putpixel seperti di Pascal"""
    if 0 <= x < LEBAR and 0 <= y < TINGGI:
        LAYAR.set_at((int(x), int(y)), color)

# 1. Garis Persamaan y = mx + c
def garis_putpixel(x1, y1, x2, y2, color):
    if x1 > x2:
        x1, x2 = x2, x1
        y1, y2 = y2, y1
    m = (y2 - y1) / (x2 - x1)
    c = y1 - m * x1
    for x in range(int(x1), int(x2) + 1):
        y = m * x + c
        putpixel(x, y, color)

# 2. Garis bawaan pygame
def garis_bawaan(x1, y1, x2, y2, color):
    pygame.draw.line(LAYAR, color, (x1, y1), (x2, y2), 1)

# 3. Algoritma DDA
def garis_dda(x1, y1, x2, y2, color):
    dx = x2 - x1
    dy = y2 - y1
    steps = int(max(abs(dx), abs(dy)))
    if steps == 0:
        putpixel(x1, y1, color)
        return
    x_inc = dx / steps
    y_inc = dy / steps
    x, y = x1, y1
    for _ in range(steps + 1):
        putpixel(round(x), round(y), color)
        x += x_inc
        y += y_inc

# 4. Algoritma Bresenham
def garis_bresenham(x1, y1, x2, y2, color):
    x, y = x1, y1
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)
    sx = 1 if x1 < x2 else -1
    sy = 1 if y1 < y2 else -1
    err = dx - dy
    while True:
        putpixel(x, y, color)
        if x == x2 and y == y2:
            break
        e2 = 2 * err
        if e2 > -dy:
            err -= dy
            x += sx
        if e2 < dx:
            err += dx
            y += sy

# ===============================
# Gambar 4 Jenis Garis
# ===============================
x1, y1, x2, y2 = 100, 80, 400, 160

garis_putpixel(x1, y1, x2, y2, (255, 0, 0))
LAYAR.blit(FONT.render("PutPixel", True, (255, 0, 0)), (420, y2 - 10))

garis_bawaan(x1, y1 + 60, x2, y2 + 60, (0, 0, 255))
LAYAR.blit(FONT.render("LineTo", True, (0, 0, 255)), (420, y2 + 50))

garis_dda(x1, y1 + 120, x2, y2 + 120, (0, 128, 0))
LAYAR.blit(FONT.render("DDA", True, (0, 128, 0)), (420, y2 + 110))

garis_bresenham(x1, y1 + 180, x2, y2 + 180, (128, 0, 128))
LAYAR.blit(FONT.render("Bresenham", True, (128, 0, 128)), (420, y2 + 170))

LAYAR.blit(FONT.render("Perbandingan 4 Jenis Garis", True, (0, 0, 0)), (200, 20))
pygame.display.flip()

# ===============================
# Loop Program
# ===============================
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
pygame.quit()
