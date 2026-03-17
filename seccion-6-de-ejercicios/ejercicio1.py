class OverheatingError(Exception):
    def __init__(self, mensaje):
        self.mensaje = mensaje

    def check_up_temperature(temp):
        if temp >= 100:
            raise OverheatingError("La temperatura de la CPU ha alcanzado el límite crítico de 100 grados centígrados.")
        elif temp >= 90:
            print("Advertencia: La temperatura de la CPU es muy alta.")    
        elif temp >= 75:       
            print("Advertencia: La temperatura de la CPU está elevada.")    
        else:        
            print("La temperatura de la CPU es normal.")
        try:    
            temperatura_actual = 95  # Cambia este valor para probar diferentes escenarios    
            check_cpu_temperature(temperatura_actual)
        except OverheatingError as e:    
            print(e)