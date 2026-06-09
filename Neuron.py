import numpy as np

# INTELIGENCIA ARTIFICIAL - 12026-0902-045-A
# Pedro Estuardo Toc Vix
# 0902 - 22 - 352
# 
# 1. Definimos los datos de la tabla OR
# Entradas (x1, x2)
entradas = np.array([
    [0, 0],
    [0, 1],
    [1, 0],
    [1, 1]
])

# Salidas esperadas (d)
objetivos = np.array([0, 1, 1, 1])

# 2. Inicialización de parámetros
# Pesos aleatorios pequeños y umbral (bias)
np.random.seed(42) # Para que los resultados sean iguales cada vez
pesos = np.random.uniform(-1, 1, 2)
umbral = 0.5
tasa_aprendizaje = 0.2
epocas = 20 # Número máximo de intentos

print(f"Pesos iniciales: {pesos}")
print(f"Umbral inicial: {umbral}\n")

# 3. Proceso de entrenamiento
for epoca in range(epocas):
    errores_en_epoca = 0
    
    for i in range(len(entradas)):
        # Calcular la suma: u = (x1*w1 + x2*w2) - umbral
        suma_lineal = np.dot(entradas[i], pesos) - umbral
        
        # Función de activación (Escalón)
        y = 1 if suma_lineal > 0 else 0
        
        # Calcular el error: e = d - y
        error = objetivos[i] - y
        
        if error != 0:
            # Ajuste de pesos: w = w + alpha * error * x
            pesos += tasa_aprendizaje * error * entradas[i]
            # Ajuste del umbral (el umbral se resta, así que se ajusta inverso)
            umbral -= tasa_aprendizaje * error
            errores_en_epoca += 1
            
    print(f"Época {epoca+1}: Errores cometidos = {errores_en_epoca}")
    
    # Si ya no hay errores, la neurona ya aprendió
    if errores_en_epoca == 0:
        print("\n¡Entrenamiento completado con éxito!")
        break

# 4. Verificación final
print("-" * 30)
print("Resultados finales:")
for i in range(len(entradas)):
    u = np.dot(entradas[i], pesos) - umbral
    y = 1 if u > 0 else 0
    print(f"Entrada: {entradas[i]} -> Salida Neurona: {y} (Esperado: {objetivos[i]})")

print(f"\nPesos finales: {pesos}")
print(f"Umbral final: {umbral}")


# ... (usa el mismo entrenamiento anterior) ...

print("\n TABLA DE VERDAD \(^.^)/")
print("X1  X2  |  Esperado (d)  |  Predicción (y)  |  ¿Correcto?")
print("-" * 55)

for i in range(len(entradas)):
    # Cálculo final
    u = np.dot(entradas[i], pesos) - umbral
    y = 1 if u > 0 else 0
    
    # Verificación visual
    exito = "✅" if y == objetivos[i] else "❌"
    
    print(f"{entradas[i][0]}   {entradas[i][1]}   |       {objetivos[i]}        |        {y}         |      {exito}")
        
#          __________
#         /          \
#         |¡LO LOGRÉ!|
#         \__________/
#        /
#    _  _
#  (> ^o^)>
#   ^---^