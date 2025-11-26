import unittest 
from cajero import CajeroAutomatico

class TestCajero(unittest.TestCase):

    def test_saldo_inicial_y_encapsulamiento(self):

        carga = {
            20000: 3,  
            10000: 4,  
        }
        cajero = CajeroAutomatico(carga_inicial=carga)

        self.assertEqual(cajero.consultar_saldo(), 100000)

        with self.assertRaises(AttributeError):

            print(cajero.__dinero)
    
    def test_retirar_monto_exacto(self):
        carga = {
            20000: 1, 
            10000: 5, 
            5000: 5,  
            2000: 10, 
            1000: 0,
            500: 10   
        }
        cajero = CajeroAutomatico(carga_inicial=carga)
        
        saldo_inicial = cajero.consultar_saldo()
        
        resultado = cajero.retirar_dinero(17500)

        esperado = {
            10000: 1,
            5000: 1,
            2000: 1,
            500: 1,
        }
  
        self.assertEqual(resultado, esperado)
        
        self.assertEqual(cajero.consultar_saldo(), saldo_inicial - 17500)
    
    def test_fondos_insuficientes(self):
     
        carga_pobre = {
            2000: 2, 
            1000: 1  
        }
        cajero = CajeroAutomatico(carga_inicial=carga_pobre)

        with self.assertRaises(ValueError):
            cajero.retirar_dinero(10000) 

        self.assertEqual(cajero.consultar_saldo(), 5000)

    def test_retiro_sin_billetes_grandes(self):
        carga_solo_dos_lucas = {
            20000: 0,
            10000: 0,
            5000: 0,
            2000: 20, 
            1000: 0,
            500: 0
        }
        cajero = CajeroAutomatico(carga_inicial=carga_solo_dos_lucas)
        

        resultado = cajero.retirar_dinero(4000)
        
        self.assertEqual(resultado.get(2000), 2)
        self.assertEqual(cajero.consultar_saldo(), 40000 - 4000)

if __name__ == '__main__':
    unittest.main()