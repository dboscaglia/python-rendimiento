# Solución
def calcular_rendimiento(precio_compra, precio_venta):
    rendimiento = ((precio_venta - precio_compra) / precio_compra) * 100
    return rendimiento

# Probando la función
compra = 100
venta = 115
rend = calcular_rendimiento(compra, venta)
print(f"Compraste a ${compra} y vendiste a ${venta}")
print(f"Rendimiento: {rend:.2f}%")  # 15.00%

# Otra prueba con pérdida
compra2 = 200
venta2 = 180
rend2 = calcular_rendimiento(compra2, venta2)
print(f"Rendimiento con pérdida: {rend2:.2f}%")  # -10.00%