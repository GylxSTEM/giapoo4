from abc import ABC, abstractmethod


class Empleado(ABC):
    def __init__(self, nombre, apellido, identificacion):
        self.nombre = nombre
        self.apellido = apellido
        self.identificacion = identificacion

    @abstractmethod
    def ingresos(self):
        pass

    def __str__(self):
        return f"{self.nombre} {self.apellido} (identificacion: {self.identificacion})"

class EmpleadoSemanal(Empleado):
    def __init__(self, nombre, apellido, identificacion, semanal):
        super().__init__(nombre, apellido, identificacion)
        self.semanal = semanal if semanal >= 0 else 0

    def ingresos(self):
        return self.semanal

    def __str__(self):
        return f"[Semanal] {super().__str__()}"

class EmpleadoPorHoras(Empleado):
    def __init__(self, nombre, apellido, identificacion, por_hora, horas_trabajadas):
        super().__init__(nombre, apellido, identificacion)
        self.por_hora = por_hora if por_hora >= 0 else 0
        self.horas_trabajadas = horas_trabajadas if 0 <= horas_trabajadas <= 168 else 0

    def ingresos(self):
        if self.horas_trabajadas <= 40:
            return self.por_hora * self.horas_trabajadas
        else:
            return 40 * self.por_hora + (self.horas_trabajadas - 40) * self.por_hora * 1.5

    def __str__(self):
        return f"[Por Horas] {super().__str__()}"

class EmpleadoPorComision(Empleado):
    def __init__(self, nombre, apellido, identificacion, ventas_totales, tasa_comision):
        super().__init__(nombre, apellido, identificacion)
        self.ventas_totales = ventas_totales if ventas_totales >= 0 else 0
        self.tasa_comision = tasa_comision if 0.0 < tasa_comision < 1.0 else 0.0

    def ingresos(self):
        return self.ventas_totales * self.tasa_comision

    def __str__(self):
        return f"[Por Comisión] {super().__str__()}"

class EmpleadoBaseMasComision(EmpleadoPorComision):
    def __init__(self, nombre, apellido, identificacion, ventas_totales, tasa_comision, salario_base):
        super().__init__(nombre, apellido, identificacion, ventas_totales, tasa_comision)
        self.salario_base = salario_base if salario_base >= 0 else 0

    def ingresos(self):
        return self.salario_base + super().ingresos()

    def __str__(self):
        return f"[Base + Comisión] {super().__str__()}"

# MENU DE INTERACCIONES 

def mostrar_menu():
    
    print("\n Sistema de Nómina ")
    print("1. Agregar un nuevo empleado")
    print("2. Listar todos los empleados")
    print("3. Modificar un empleado")
    print("4. Eliminar un empleado")
    print("5. Calcular y mostrar nómina total")
    print("6. Salir")
    

def obtener_num(mensaje):
    
    while True:
        try:
            valor = float(input(mensaje))
            return valor
        except ValueError:
            print("Error: Por favor, introduce un valor numérico válido.")

def agregar_empleado(nomina):
    
    print("\n Agregar Nuevo Empleado ")
    nombre = input("Nombre: ")
    apellido = input("Apellido: ")
    identificacion = input("Identificación: ")

    print("\nSeleccione el tipo de empleado:")
    print("1. Semanal")
    print("2. Por Horas")
    print("3. Por Comisión")
    print("4. Salario Base + Comisión")
    tipo_empleado = input("Opción: ")

    nuevo_empleado = None
    if tipo_empleado == '1':
        salario = obtener_num("Salario semanal: ")
        nuevo_empleado = EmpleadoSemanal(nombre, apellido, identificacion, salario)
    elif tipo_empleado == '2':
        sueldo_hora = obtener_num("Sueldo por hora: ")
        horas = obtener_num("Horas trabajadas en la semana: ")
        nuevo_empleado = EmpleadoPorHoras(nombre, apellido, identificacion, sueldo_hora, horas)
    elif tipo_empleado == '3':
        ventas = obtener_num("Ventas totales de la semana: ")
        tasa = obtener_num("Tasa de comisión (ej. 0.06 para 6%): ")
        nuevo_empleado = EmpleadoPorComision(nombre, apellido, identificacion, ventas, tasa)
    elif tipo_empleado == '4':
        salario_base = obtener_num("Salario base: ")
        ventas = obtener_num("Ventas totales de la semana: ")
        tasa = obtener_num("Tasa de comisión (ej. 0.04 para 4%): ")
        nuevo_empleado = EmpleadoBaseMasComision(nombre, apellido, identificacion, ventas, tasa, salario_base)
    else:
        print("Tipo de empleado no válido.")
        return

    nomina.append(nuevo_empleado)
    print(f"\n Empleado '{nombre} {apellido}' agregado correctamente ")

def listar_empleados(nomina):
    """Muestra la lista de empleados actuales."""
    print("\n  Lista de Empleados  ")
    if not nomina:
        print("No hay empleados registrados en la nómina.")
        return
    
    for i, empleado in enumerate(nomina):
        print(f"{i}. {empleado}")

def modificar_empleado(nomina):
    
    listar_empleados(nomina)
    if not nomina:
        return
    
    try:
        indice = int(input("\nIntroduce el número del empleado que quieres modificar: "))
        if 0 <= indice < len(nomina):
            empleado = nomina[indice]
            print(f"Modificando a: {empleado}")

            if isinstance(empleado, EmpleadoSemanal):
                empleado.semanal = obtener_num("Nuevo salario semanal: ")
            elif isinstance(empleado, EmpleadoPorHoras):
                empleado.por_hora = obtener_num("Nuevo sueldo por hora: ")
                empleado.horas_trabajadas = obtener_num("Nuevas horas trabajadas: ")
            elif isinstance(empleado, EmpleadoBaseMasComision): 
                empleado.salario_base = obtener_num("Nuevo salario base: ")
                empleado.ventas_totales = obtener_num("Nuevas ventas totales: ")
                empleado.tasa_comision = obtener_num("Nueva tasa de comisión: ")
            elif isinstance(empleado, EmpleadoPorComision):
                empleado.ventas_totales = obtener_num("Nuevas ventas totales: ")
                empleado.tasa_comision = obtener_num("Nueva tasa de comisión: ")

            print("\n Empleado correctamente exitosamente")
        else:
            print("Error: Número de empleado fuera de rango.")
    except ValueError:
        print("Error: Debes introducir un número.")

def eliminar_empleado(nomina):
    """Elimina un empleado de la lista."""
    listar_empleados(nomina)
    if not nomina:
        return
    
    try:
        indice = int(input("\nIntroduce el número del empleado que quieres eliminar: "))
        if 0 <= indice < len(nomina):
            empleado_eliminado = nomina.pop(indice)
            print(f"\n Empleado '{empleado_eliminado}' eliminado correctamente")
        else:
            print("Error: Número de empleado fuera de rango.")
    except ValueError:
        print("Introduzca un número ")

def calcular_nomina_total(nomina):
    
    print("\n   Cálculo de Nómina ")
    if not nomina:
        print("No hay empleados para calcular la nómina.")
        return
    
    total_nomina = 0
    for empleado in nomina:
        ingresos_empleado = empleado.ingresos()
        total_nomina += ingresos_empleado
        print(f"Empleado: {empleado}\n  -> Ingresos: ${ingresos_empleado:,.2f}\n")
    
    print("-" * 28)
    print(f" Total de la nómina: ${total_nomina:,.2f}")
    print("-" * 28)


# MAIN

if __name__ == "__main__":
    # Lista de empleados
    nomina = [
        EmpleadoSemanal("Gylmar", "Rodriguez", "1.092.534.548", 800.00),
        EmpleadoPorHoras("Alejandro", "Olaya", "1.033.097.809", 16.75, 40)
    ]

    while True:
        mostrar_menu()
        opcion = input("Elige una opción: ")

        if opcion == '1':
            agregar_empleado(nomina)
        elif opcion == '2':
            listar_empleados(nomina)
        elif opcion == '3':
            modificar_empleado(nomina)
        elif opcion == '4':
            eliminar_empleado(nomina)
        elif opcion == '5':
            calcular_nomina_total(nomina)
        elif opcion == '6':
            break
        else:
            print("Opción no válida")
        
        input("\nPresiona Enter para continuar...")
        