class CajeroAutomatico:
    def __init__(self, carga_inicial):
        """
        carga_inicial: Es un diccionario, ej: {20000: 0, 2000: 20}
        """
        self.__stock = carga_inicial
        
        self.__dinero = 0
        for valor, cantidad in self.__stock.items():
            self.__dinero += (valor * cantidad)
            
        self.billetes = sorted(self.__stock.keys(), reverse=True)

    def consultar_saldo(self):
        return self.__dinero

    def retirar_dinero(self, monto_a_retirar):
        if monto_a_retirar > self.__dinero:
            raise ValueError("Fondos insuficientes")
        
        desglose = {}
        monto_pendiente = monto_a_retirar

        for billete in self.billetes:
            if monto_pendiente >= billete:
                
                necesarios = monto_pendiente // billete
                
                disponibles = self.__stock.get(billete, 0)
                
                a_tomar = min(necesarios, disponibles)
                
                if a_tomar > 0:
                    desglose[billete] = a_tomar
                    monto_pendiente -= (a_tomar * billete)

        if monto_pendiente > 0:
            raise ValueError("No hay combinación de billetes para este monto")

        self.__actualizar_stock(desglose)
        self.__dinero -= monto_a_retirar

        return desglose

    def __actualizar_stock(self, desglose_retiro):
        """Método privado auxiliar para restar los billetes usados"""
        for billete, cantidad in desglose_retiro.items():
            self.__stock[billete] -= cantidad