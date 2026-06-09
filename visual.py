
from modelos import NoSocio, Abonado, Socio, Plata, Infantil, EntradaVIP, Tribuna, Palco

class VistaConsola:
    def mostrar_menu(self):
        print("\n=== MENU PRINCIPAL ===")
        print("1. Registrar un tipo de Persona (Socio, Abonado, No Socio)")
        print("2. Registrar un tipo de Entrada (VIP, Tribuna, Palco)")
        print("3. Selecciona la persona a modificar")
        print("4. Ver Personas registradas")
        print("5. Ver Entradas registradas")
        print("6. Borrar una Persona")
        print("7. Salir")
        print("======================")
        return input("Elija una opcion: ")

    def registrar_persona_view(self):
        print("\n--- TIPO DE PERSONA ---")
        print("1. No Socio")
        print("2. Abonado")
        print("3. Socio")
        tipo = input("Seleccione el tipo: ")

      
        nombre = input("Nombre: ")
        id_num = input("Numero de Identificacion: ")
        edad_texto = input("Edad: ")
        edad = int(edad_texto) if edad_texto.isdigit() else 0

       
        if tipo == "1":
            num_cuenta = input("Numero de Cuenta: ")
            return NoSocio(nombre, id_num, edad, num_cuenta)

        elif tipo == "2":
            num_abono = input("Numero de Abono: ")
            fecha_abono = input("Fecha de Abono: ")
            return Abonado(nombre, id_num, edad, num_abono, fecha_abono)

        elif tipo == "3":
            num_socio = input("Numero de Socio: ")
            fecha_socio = input("Fecha del Socio: ")
            tiempo = input("Tiempo de Socio (ej. 2 anios): ")
            
        
            print("¿Asignar un Carnet?")
            print("1. Plata | 2. Infantil | 3. Ninguno")
            tipo_carnet = input("Elija opcion de carnet: ")
            
            mi_carnet = None
            if tipo_carnet in ["1", "2"]:
                fecha_c = input("Fecha del carnet: ")
                num_c = input("Numero del carnet: ")
                cuota = input("Cuota: ")
                
                if tipo_carnet == "1":
                    descuento = input("Descuento (Plata): ")
                    mi_carnet = Plata(fecha_c, num_c, cuota, descuento)
                elif tipo_carnet == "2":
                    rebaja = input("Rebaja (Infantil): ")
                    mi_carnet = Infantil(fecha_c, num_c, cuota, rebaja)
            
            return Socio(nombre, id_num, edad, num_socio, fecha_socio, tiempo, mi_carnet)
        
        else:
            print("Tipo no valido.")
            return None

    def registrar_entrada_view(self):
        print("\n--- TIPO DE ENTRADA ---")
        print("1. Entrada VIP")
        print("2. Tribuna")
        print("3. Palco")
        tipo = input("Seleccione el tipo: ")

        
        localizador = input("Localizador: ")
        precio = input("Precio: ")

       
        if tipo == "1":
            numero_vip = input("Numero VIP: ")
            return EntradaVIP(localizador, precio, numero_vip)

        elif tipo == "2":
            num_asiento = input("Numero de asiento: ")
            grada = input("Grada: ")
            return Tribuna(localizador, precio, num_asiento, grada)

        elif tipo == "3":
            id_palco = input("ID del Palco: ")
            zona = input("Zona: ")
            return Palco(localizador, precio, id_palco, zona)
        
        else:
            print("Tipo no valido.")
            return None

    def mostrar_lista(self, titulo, lista):
        print("\n-- " + titulo + " --")
        if len(lista) == 0:
            print("No hay registros todavia.")
        else:
            contador = 1
            for elemento in lista:
                print(str(contador) + ". " + str(elemento))
                contador += 1

    def pedir_indice(self, accion):
        indice = input("\nIngrese el numero del registro a " + accion + ": ")
        if indice.isdigit():
            return int(indice) - 1
        return -1

    def mostrar_mensaje(self, mensaje):
        print(mensaje)