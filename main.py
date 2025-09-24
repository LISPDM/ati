from carro import Carro
from jogos import Jogos

meu_carro = Carro()
meu_carro.definir_marca('Golf')
meu_carro.definir_modelo('Volkswagen')
print('Carro:', meu_carro.marca, meu_carro.modelo)

meus_jogos = Jogos()
meus_jogos.definir_console('Playstation')
meus_jogos.definir_genero('Aventura')
print('Jogo:', meus_jogos.console, meus_jogos.genero)