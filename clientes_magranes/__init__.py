class cliente: 
    def __init__(self, nombre, email, direccion, historial=None):
        self.nombre=nombre
        self.email=email
        self.direccion=direccion
        self.historial=historial if historial is not None else []

    def agregar_carrito (self, producto):
        self.historial.append(producto)
        print(f"{producto} agregado al historial de {self.nombre}")

    def mostrar_historial (self):
        if not self.historial:
            return f"{self.nombre} no tiene compras registradas."
    
        return f"Historial de {self.nombre}: " + ", ".join(self.historial)

    def __str__(self):
        return f"Cliente: {self.nombre}, Email: {self.email}, Dirección: {self.direccion}"