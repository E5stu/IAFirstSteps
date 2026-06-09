import turtle

# Configuración de la ventana
ventana = turtle.Screen()
ventana.bgcolor("lightblue")
ventana.title("Kirby en Python")

# Configurar el lápiz
kirby = turtle.Turtle()
kirby.speed(5)
kirby.pensize(2)

# Función para dibujar un círculo con color de relleno
def dibujar_figura(radio, color, x, y):
    kirby.penup()
    kirby.goto(x, y)
    kirby.pendown()
    kirby.fillcolor(color)
    kirby.begin_fill()
    kirby.circle(radio)
    kirby.end_fill()

# 1. Cuerpo
dibujar_figura(100, "pink", 0, -100)

# 2. Brazos
dibujar_figura(35, "pink", -80, -120)  # Brazo izquierdo
dibujar_figura(35, "pink", 80, -120)   # Brazo derecho

# 3. Pies
dibujar_figura(45, "red", -50, -150)   # Pie izquierdo
dibujar_figura(45, "red", 50, -150)    # Pie derecho

# 4. Ojos (usando óvalos simplificados y círculos)
def dibujar_ojo(x, y):
    dibujar_figura(18, "black", x, y)
    # Brillo de los ojos (círculos blancos)
    dibujar_figura(6, "white", x + 5, y + 6)
    dibujar_figura(3, "white", x - 5, y - 2)

dibujar_ojo(-30, -20)  # Ojo izquierdo
dibujar_ojo(30, -20)   # Ojo derecho

# 5. Mejillas
dibujar_figura(15, "hotpink", -55, -60) # Mejilla izquierda
dibujar_figura(15, "hotpink", 55, -60)  # Mejilla derecha

# 6. Boca
kirby.penup()
kirby.goto(0, -60)
kirby.pendown()
kirby.pencolor("black")
kirby.setheading(-60)
kirby.circle(20, 120)

# Ocultar el cursor y cerrar al hacer clic
kirby.hideturtle()
turtle.done()
