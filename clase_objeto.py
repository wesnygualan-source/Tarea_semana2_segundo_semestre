# En el siguiente código se define una clase llamada libro

print("Definición de la clase libro")
print("")

class Libro: # Creamos la clase libro
    def __init__(self, asignatura, autor, editorial, año_publicacion): # Definimos el método constructor de la clase libro y sus atributos
        self.asignatura = asignatura # Atributo asignatura
        self.autor = autor # Atributo autor
        self.editorial = editorial # Atributo editorial
        self.año_publicacion = año_publicacion # Atributo año de publicación
       
    # Crear métodos para la clase libro
    def mostrar_informacion(self): # Método para mostrar información de la clase libro
        print(f"El  siguiente libro corresponde al área de {self.asignatura} ")
        print(f"El autor del libro es {self.autor}")
        print(f"El libro fue publicado por la editorial {self.editorial}")
        print(f"El libro fue publicado en el año {self.año_publicacion}")   
        
    def actualizar_año_publicacion(self, nuevo_año): # Método para actualizar el año de publicación del libro
        self.año_publicacion = nuevo_año # Actualizamos el año de publicación del libro
        print(f"El año de publicación del libro ha sido actualizado a {self.año_publicacion}") # Imprimimos el año de publicación actualizado

# ===== CREACIÓN DE OBJETOS =====

libro1 = Libro( # Creamos un objeto de la clase libro llamado libro1
    "Matemáticas",
    "Aurelio Baldor",
    "Publicaciones Cultural",
    2015
)

libro2 = Libro(
    "Cálculo",
    "James Stewart",
    "Cengage Learning",
    2016
)

libro3 = Libro(
    "Física",
    "Paul Tipler",
    "Reverté",
    2018
)

libro4 = Libro(
    "Física",
    "Paul Tippens",
    "MC GRAW HILL",
    2012
)

# ===== UTILIZACIÓN DE LOS MÉTODOS =====

# Imprimir la información correspondiente a cada libro 

print("\nInformación del primer libro")
libro1.mostrar_informacion()

print("\nInformación del segundo libro")
libro2.mostrar_informacion()

print("\nInformación del tercer libro")
libro3.mostrar_informacion()

print("\nInformación del cuarto libro")
libro4.mostrar_informacion()

# Actualizar el año correspondiente a cada libro y mostrar la información actualizada

print("\nActualización del primer libro")
libro1.actualizar_año_publicacion(2022)

print("\nInformación actualizada del primer libro")
libro1.mostrar_informacion()
