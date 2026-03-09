# Elabore una clase padre llamada articulo, con parametros
# obligatorios y opcionales. Instancie 3 objetos diferentes de esta
# clase. Luego elabore una clase Electronico/Vehiculo ... etc que herede
# los atributos de su clase padre y sobreescriba su metodo __str__

# ─────────────────────────────────────────────
# Clase Padre
# ─────────────────────────────────────────────
class Articulo:
    """Clase padre que representa un artículo genérico."""

    def __init__(self, nombre: str, precio: float, marca: str = "Genérica", disponible: bool = True):
        """
        Parámetros obligatorios: nombre, precio
        Parámetros opcionales:   marca, disponible
        """
        self.nombre     = nombre
        self.precio     = precio
        self.marca      = marca       # opcional
        self.disponible = disponible  # opcional

    def __str__(self):
        estado = "Disponible" if self.disponible else "Agotado"
        return (f"Artículo : {self.nombre}\n"
                f"  Marca  : {self.marca}\n"
                f"  Precio : ${self.precio:.2f}\n"
                f"  Estado : {estado}")


# ─────────────────────────────────────────────
# 3 instancias de la clase padre
# ─────────────────────────────────────────────
a1 = Articulo("Cuaderno", 3500)
a2 = Articulo("Bolígrafo", 1200, marca="Pilot")
a3 = Articulo("Mochila",   45000, marca="Totto", disponible=False)

print("=== Artículos ===")
print(a1); print()
print(a2); print()
print(a3); print()


# ─────────────────────────────────────────────
# Clase Hija – Electronico
# ─────────────────────────────────────────────
class Electronico(Articulo):
    """Hereda de Articulo y agrega atributos propios de electrónicos."""

    def __init__(self, nombre: str, precio: float, marca: str = "Genérica",
                 disponible: bool = True, garantia_meses: int = 12, voltaje: int = 110):
        super().__init__(nombre, precio, marca, disponible)
        self.garantia_meses = garantia_meses  # atributo propio
        self.voltaje        = voltaje         # atributo propio

    # Sobreescritura de __str__
    def __str__(self):
        estado = "Disponible" if self.disponible else "Agotado"
        return (f"[Electronico] : {self.nombre}\n"
                f"  Marca        : {self.marca}\n"
                f"  Precio       : ${self.precio:.2f}\n"
                f"  Estado       : {estado}\n"
                f"  Garantía     : {self.garantia_meses} meses\n"
                f"  Voltaje      : {self.voltaje}V")


# ─────────────────────────────────────────────
# Instancias de la clase hija
# ─────────────────────────────────────────────
e1 = Electronico("Laptop", 2_500_000, marca="Lenovo", garantia_meses=24, voltaje=110)
e2 = Electronico("Audífonos", 150_000, marca="Sony", disponible=False, garantia_meses=6)

print("=== Electrónicos ===")
print(e1); print()
print(e2); print()

# Verificar herencia
print(f"¿e1 es instancia de Electronico? {isinstance(e1, Electronico)}")
print(f"¿e1 es instancia de Articulo?    {isinstance(e1, Articulo)}")
