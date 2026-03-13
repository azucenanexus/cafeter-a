##2. Gestión de Pedidos en una Cafetería

## 1. Módulo de Personas (Herencia) 
class Persona():
    def __init__(self, nombre, email):
        self.nombre = nombre
        self.email = email

    def login(self):
        print(f"{self.nombre} ha iniciado sesión.")

    def actualizarPerfil(self, nuevoNombre, nuevoEmail):
        self.nombre = nuevoNombre
        self.email = nuevoEmail
        print("Se ha actualizado el perfil.")

class Cliente(Persona):
    def __init__(self, nombre, email, puntosFidelidad=0):
        super().__init__(nombre, email)

        self.puntosFidelidad = puntosFidelidad
        self.historialPedidos = []

    def realizarPedido(self):
        print(f"{self.nombre} ha realizado un pedido.")

    def consultarHistorial(self):
        print(f"{self.nombre} está consultando el historial.")

    def canjearPuntos(self, puntos):
        self.puntosFidelidad -= puntos
        print("Se han canjeado los puntos. Te quedan:", self.puntosFidelidad)

class Empleado(Persona):
    def __init__(self, nombre, email, rol, inventario):
        super().__init__(nombre, email)

        self.rol = rol
        self.inventario = inventario

    def actualizarInventario(self, nombre_producto, cantidad):
        self.inventario.ingredientes[nombre_producto] = self.inventario.ingredientes.get(nombre_producto, 0) + cantidad
        print(f"Inventario actualizado: {nombre_producto} tiene {self.inventario.ingredientes[nombre_producto]}")

    def cambiarEstadoPedido(self, pedido, estado):
        pedido.estado = estado
        print(f"El pedido ahora está: {estado}")


## 2. Módulo de Productos 
class ProductoBase():
    def __init__(self, idproducto, nombre, precioBase):
        self.idproducto = idproducto
        self.nombre = nombre
        self.precioBase = precioBase

class Bebida(ProductoBase):
    def __init__(self, idProducto, nombre, precioBase, tamaño, temperatura):
        super().__init__(idProducto, nombre, precioBase)

        self.tamaño = tamaño
        self.temperatura = temperatura
        self.modificadores = []

    def agregarExtra(self, extra):
        self.modificadores.append(extra)
        print(f"Se agregó el extra: {extra}")

    def calcularPrecioFinal(self):
        return self.precioBase + len(self.modificadores)
    
class Postre(ProductoBase):
    def __init__(self, idProducto, nombre, precioBase, esVegano=False, sinGluten=False):
        super().__init__(idProducto, nombre, precioBase)
        self.esVegano = esVegano
        self.sinGluten = sinGluten

    def calcularPrecioFinal(self):
        return self.precioBase


## 3. Logística y Ventas
class Pedido:
    def __init__(self, idproducto):
        self.idproducto = idproducto
        self.productos = []
        self.estado = "pendiente"

    def agregarProducto(self, producto):
        self.productos.append(producto)

    def calcularPrecioFinal(self):
        return sum(x.calcularPrecioFinal() for x in self.productos)

    def cambiarEstado(self, nuevo_estado):
        self.estado = nuevo_estado
        print(f"El pedido ahora está: {nuevo_estado}")

class Inventario:
    def __init__(self):
        self.ingredientes = {}

    def reducir_stock(self, nombre, cantidad):
        if nombre in self.ingredientes and self.ingredientes[nombre] >= cantidad:
            self.ingredientes[nombre] -= cantidad
            print(f"Stock reducido: {nombre} ahora tiene {self.ingredientes[nombre]}")
        else:
            self.notificar_faltante(nombre)

    def notificar_faltante(self, nombre):
        print(f"No queda suficiente {nombre} en el inventario.")