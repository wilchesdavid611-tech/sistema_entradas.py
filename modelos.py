
class Carnet:
    def __init__(self, fecha_carnet, num_carnet, cuota):
        self.fecha_carnet = fecha_carnet
        self.num_carnet = num_carnet
        self.cuota = cuota

class Plata(Carnet):
    def __init__(self, fecha_carnet, num_carnet, cuota, descuento):
        super().__init__(fecha_carnet, num_carnet, cuota)
        self.descuento = descuento

class Infantil(Carnet):
    def __init__(self, fecha_carnet, num_carnet, cuota, rebaja):
        super().__init__(fecha_carnet, num_carnet, cuota)
        self.rebaja = rebaja

class Entrada:
    def __init__(self, localizador, precio):
        self.localizador = localizador
        self.precio = precio

    def __str__(self):
        return "Localizador: " + self.localizador + " | Precio: $" + str(self.precio)

class EntradaVIP(Entrada):
    def __init__(self, localizador, precio, numero_vip):
        super().__init__(localizador, precio)
        self.numero_vip = numero_vip

    def __str__(self):
        return "[VIP] " + super().__str__() + " | Num VIP: " + self.numero_vip

class Tribuna(Entrada):
    def __init__(self, localizador, precio, num_asiento, grada):
        super().__init__(localizador, precio)
        self.num_asiento = num_asiento
        self.grada = grada

    def __str__(self):
        return "[TRIBUNA] " + super().__str__() + " | Asiento: " + self.num_asiento + " | Grada: " + self.grada

class Palco(Entrada):
    def __init__(self, localizador, precio, id_palco, zona):
        super().__init__(localizador, precio)
        self.id_palco = id_palco
        self.zona = zona

    def __str__(self):
        return "[PALCO] " + super().__str__() + " | ID Palco: " + self.id_palco + " | Zona: " + self.zona

class Persona:
    def __init__(self, nombre, numero_identificacion, edad):
        self.nombre = nombre
        self.numero_identificacion = numero_identificacion
        self.edad = edad

    def __str__(self):
        return "Nombre: " + self.nombre + " | ID: " + self.numero_identificacion + " | Edad: " + str(self.edad)

class NoSocio(Persona):
    def __init__(self, nombre, numero_identificacion, edad, num_cuenta):
        super().__init__(nombre, numero_identificacion, edad)
        self.num_cuenta = num_cuenta

    def __str__(self):
        return "[NO SOCIO] " + super().__str__() + " | Num Cuenta: " + self.num_cuenta

class Abonado(Persona):
    def __init__(self, nombre, numero_identificacion, edad, num_abono, fecha_abono):
        super().__init__(nombre, numero_identificacion, edad)
        self.num_abono = num_abono
        self.fecha_abono = fecha_abono

    def __str__(self):
        return "[ABONADO] " + super().__str__() + " | Abono: " + self.num_abono + " | Fecha Abono: " + self.fecha_abono

class Socio(Persona):
    def __init__(self, nombre, numero_identificacion, edad, num_socio, fecha_socio, tiempo_socio, carnet=None):
        super().__init__(nombre, numero_identificacion, edad)
        self.num_socio = num_socio
        self.fecha_socio = fecha_socio
        self.tiempo_socio = tiempo_socio
        self.carnet = carnet

    def __str__(self):
        texto = "[SOCIO] " + super().__str__() + " | Num Socio: " + self.num_socio + " | Tiempo: " + self.tiempo_socio
        if self.carnet != None:
            texto += " | Tiene Carnet asociado"
        return texto