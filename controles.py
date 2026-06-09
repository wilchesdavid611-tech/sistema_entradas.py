
class ControladorSistema:
    def __init__(self):
        self.lista_de_personas = []
        self.lista_de_entradas = []

    def agregar_persona(self, nueva_persona):
        self.lista_de_personas.append(nueva_persona)

    def agregar_entrada(self, nueva_entrada):
        self.lista_de_entradas.append(nueva_entrada)

    def obtener_personas(self):
        return self.lista_de_personas

    def obtener_entradas(self):
        return self.lista_de_entradas
    
    def obtener_persona_por_indice(self, indice):
        if 0 <= indice < len(self.lista_de_personas):
            return self.lista_de_personas[indice]
        return None

    def actualizar_persona(self, indice, nuevo_nombre, nueva_identificacion, nueva_edad):
        persona = self.obtener_persona_por_indice(indice)
        if persona is not None:
            if nuevo_nombre != "":
                persona.nombre = nuevo_nombre
            if nueva_identificacion != "":
                persona.numero_identificacion = nueva_identificacion
            if nueva_edad != -1:
                persona.edad = nueva_edad
            return True
        return False

    def borrar_persona(self, indice):
        if 0 <= indice < len(self.lista_de_personas):
            return self.lista_de_personas.pop(indice)
        return None