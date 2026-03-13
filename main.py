from cafetería import Persona, Cliente, Empleado, Bebida, Postre, Pedido, Inventario

print("--- REGISTRO MANUAL DE BEBIDAS (10 OBJETOS) ---")

p1 = Bebida(1, "Latte", 50, "Grande", "Caliente")
p2 = Bebida(2, "Capuccino", 45, "Mediano", "Caliente")
p3 = Bebida(3, "Americano", 35, "Grande", "Caliente")
p4 = Bebida(4, "Mocha", 55, "Grande", "Caliente")
p5 = Bebida(5, "Chocolate", 40, "Mediano", "Caliente")
p6 = Bebida(6, "Frappe", 60, "Grande", "Fría")
p7 = Bebida(7, "Té", 30, "Mediano", "Caliente")
p8 = Bebida(8, "Matcha Latte", 50, "Mediano", "Caliente")
p9 = Bebida(9, "Cold Brew", 55, "Grande", "Fría")
p10 = Bebida(10, "Chai Latte", 50, "Mediano", "Caliente")

print(p1.nombre, "creada con precio", p1.precioBase)
print(p2.nombre, "creada con precio", p2.precioBase)
print(p3.nombre, "creada con precio", p3.precioBase)
print(p4.nombre, "creada con precio", p4.precioBase)
print(p5.nombre, "creada con precio", p5.precioBase)
print(p6.nombre, "creada con precio", p6.precioBase)
print(p7.nombre, "creada con precio", p7.precioBase)
print(p8.nombre, "creada con precio", p8.precioBase)
print(p9.nombre, "creada con precio", p9.precioBase)
print(p10.nombre, "creada con precio", p10.precioBase)


print("\n--- REGISTRO MANUAL DE POSTRES (10 OBJETOS) ---")

po1 = Postre(1, "Brownie", 25)
po2 = Postre(2, "Cheesecake", 35)
po3 = Postre(3, "Galleta", 15)
po4 = Postre(4, "Pastel de chocolate", 40)
po5 = Postre(5, "Cupcake", 20)
po6 = Postre(6, "Donut", 18)
po7 = Postre(7, "Tarta de manzana", 30)
po8 = Postre(8, "Muffin", 22)
po9 = Postre(9, "Panqué", 28)
po10 = Postre(10, "Croissant", 26)

print(po1.nombre, "creado con precio", po1.precioBase)
print(po2.nombre, "creado con precio", po2.precioBase)
print(po3.nombre, "creado con precio", po3.precioBase)
print(po4.nombre, "creado con precio", po4.precioBase)
print(po5.nombre, "creado con precio", po5.precioBase)
print(po6.nombre, "creado con precio", po6.precioBase)
print(po7.nombre, "creado con precio", po7.precioBase)
print(po8.nombre, "creado con precio", po8.precioBase)
print(po9.nombre, "creado con precio", po9.precioBase)
print(po10.nombre, "creado con precio", po10.precioBase)


print("\n--- REGISTRO DE PEDIDOS ---")

ped1 = Pedido(1)
ped2 = Pedido(2)
ped3 = Pedido(3)
ped4 = Pedido(4)
ped5 = Pedido(5)
ped6 = Pedido(6)
ped7 = Pedido(7)
ped8 = Pedido(8)
ped9 = Pedido(9)
ped10 = Pedido(10)

print("Pedido", ped1.idproducto, "creado con estado", ped1.estado)
print("Pedido", ped2.idproducto, "creado con estado", ped2.estado)
print("Pedido", ped3.idproducto, "creado con estado", ped3.estado)
print("Pedido", ped4.idproducto, "creado con estado", ped4.estado)
print("Pedido", ped5.idproducto, "creado con estado", ped5.estado)
print("Pedido", ped6.idproducto, "creado con estado", ped6.estado)
print("Pedido", ped7.idproducto, "creado con estado", ped7.estado)
print("Pedido", ped8.idproducto, "creado con estado", ped8.estado)
print("Pedido", ped9.idproducto, "creado con estado", ped9.estado)
print("Pedido", ped10.idproducto, "creado con estado", ped10.estado)


print("\n--- PRUEBA DE MÉTODOS ---")

p1.agregarExtra("Leche extra")
p1.agregarExtra("Jarabe de vainilla")

ped1.agregarProducto(p1)
ped1.agregarProducto(po1)

print("Total del pedido:", ped1.calcularPrecioFinal())

ped1.cambiarEstado("Listo")