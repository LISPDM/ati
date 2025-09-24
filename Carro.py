    class Carro:
        modelo = 'nao definida'
        marca = 'nao definida'

        def definir_modelo(self,novo_modelo):
            self.modelo = novo_modelo

        def definir_marca(self,nova_marca):
            self.marca = nova_marca
        
        meu_carro = Carro()
        meu_carro.definir_modelo('Golf')
        meu_carro.definir_marca ('Volkswagen')

        print('modelo:', meu_carro.modelo)
        print('marca:', meu_carro.marca)

        


