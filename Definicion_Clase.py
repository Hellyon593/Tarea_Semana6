# ---------- Clase Base ----------
class Persona:
    """
    Clase Persona
    Demuestra el concepto de clase y Encapsulación
    """

    def __init__(self, nombre, edad):
        # Atributos encapsulados
        self.__nombre = nombre
        self.__edad = edad

    # (encapsulación)
    def get_nombre(self):
        return self.__nombre

    def get_edad(self):
        return self.__edad

    #  (polimorfismo)
    def mostrar_info(self):
        return f"Nombre: {self.__nombre}, Edad: {self.__edad}"

# ---------- Clase Derivada ----------
class Estudiante(Persona):
    """
    Clase Estudiante
    Demuestra Herencia y Polimorfismo
    """

    def __init__(self, nombre: object, edad: object, carrera: object) -> None:
        # Llamada al constructor de la clase base
        super().__init__(nombre, edad)
        self.__carrera = carrera  # Encapsulado

    # Getter
    def get_carrera(self):
        return self.__carrera

    # (polimorfismo)
    def mostrar_info(self):
        return (f"Nombre: {self.get_nombre()}, "
                f"Edad: {self.get_edad()}, "
                f"Carrera: {self.__carrera}")


# ---------- Programa Principal ----------
if __name__ == "__main__":
    # Creación de objetos (instancias)
    persona1 = Persona("Patricio Rojas", 33)
    estudiante1 = Estudiante("Klever Monteros", 23, "Tecnologias de la informacion")

    # Uso de métodos
    print("Información de la Persona:")
    print(persona1.mostrar_info())

    print("\nInformación del Estudiante:")
    print(estudiante1.mostrar_info())