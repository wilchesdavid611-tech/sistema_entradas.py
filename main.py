
from controles import ControladorSistema
from visual import VistaConsola

def iniciar_programa():
    controlador = ControladorSistema()
    vista = VistaConsola()
    
    sistema_activo = True

    while sistema_activo:
        opcion = vista.mostrar_menu()

        if opcion == "1":
           
            nueva_persona = vista.registrar_persona_view()
            if nueva_persona != None:
                controlador.agregar_persona(nueva_persona)
                vista.mostrar_mensaje("¡Persona registrada con exito!")

        elif opcion == "2":
            
            nueva_entrada = vista.registrar_entrada_view()
            if nueva_entrada != None:
                controlador.agregar_entrada(nueva_entrada)
                vista.mostrar_mensaje("¡Entrada registrada con exito!")

        elif opcion == "3":
               
            lista = controlador.obtener_personas()


            if len(lista) == 0:
                vista.mostrar_mensaje("No hay personas registradas para modificar.")
            else:
                vista.mostrar_lista("SELECCIONE PERSONA A MODIFICAR", lista)
                indice = vista.pedir_indice("modificar")
                
                persona_actual = controlador.obtener_persona_por_indice(indice)
                
                if persona_actual != None:
                    print("Escriba los nuevos datos (deje vacío si no desea cambiar algo):")
                    n_nombre = input(f"Nombre ({persona_actual.nombre}): ")
                    n_id = input(f"ID ({persona_actual.numero_identificacion}): ")
                    n_edad_texto = input(f"Edad ({persona_actual.edad}): ")
                    
                    n_edad = int(n_edad_texto) if n_edad_texto.isdigit() else -1
                    
                    controlador.actualizar_persona(indice, n_nombre, n_id, n_edad)
                    vista.mostrar_mensaje("¡Datos actualizados con éxito!")
                else:
                    vista.mostrar_mensaje("Error: Número de persona no válido.")
        
        elif opcion == "4":
            
            lista = controlador.obtener_personas()
            vista.mostrar_lista("PERSONAS REGISTRADAS", lista)

        elif opcion == "5":
          
            lista = controlador.obtener_entradas()
            vista.mostrar_lista("ENTRADAS REGISTRADAS", lista)

        elif opcion == "6":
          
            lista = controlador.obtener_personas()
            if len(lista) > 0:
                vista.mostrar_lista("PERSONAS REGISTRADAS", lista)
                indice = vista.pedir_indice("borrar")
                borrado = controlador.borrar_persona(indice)
                if borrado != None:
                    vista.mostrar_mensaje("Se ha borrado a: " + borrado.nombre)
                else:
                    vista.mostrar_mensaje("Numero no valido.")
            else:
                vista.mostrar_mensaje("No hay personas para borrar.")

        elif opcion == "7":
            vista.mostrar_mensaje("Saliendo del programa...")
            sistema_activo = False

        else:
            vista.mostrar_mensaje("Opcion incorrecta.")

if __name__ == "__main__":
    iniciar_programa()