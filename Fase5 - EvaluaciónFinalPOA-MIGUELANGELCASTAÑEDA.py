#Nombre: Miguel angel Castañeda
#Grupos: 213022A_2201
#Programa: Ingeniria en sistemas
#Codigo fuente: autoria propia
#problema 2

#gestion de precios de un menu de un restaurante

#menu del restaurante

menu= [
    ["Hamburguesa","Comida rapida", 25000],
["Pizza","Comida rapida", 15000],
["Sancocho","Sopas", 12000],
["Ensalada","Comida saludable", 10000],
["Jugo natural","Bebidas", 8000],
["churrasco","carne", 30000],
]

#calcular precio final
def precio_final(precio_base,umbral=20000):
    
    #aplicar el descuento del 15% si cumple la condicion
    if precio_base > umbral:
       precio_final = precio_base - (precio_base * 0.15)
    else:
        precio_final = precio_base
    return precio_final

#muestra de resultados

print("MENU DEL RESTAURANTE")
print("-" * 50)

for producto in menu:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]
    
    total= precio_final(precio_base)

    
    
    print(f"producto: {nombre}")
    print(f"Categoria: {categoria}")
    print(f"Precio base: ${precio_base}")
    print(f"Precio final: ${total}")
    print("-" * 50)
    
    