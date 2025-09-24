class Jogos:
    console = 'nao definida'
    genero = 'nao definida'

    def definir_console(self,tipos_de_console):
        self.console = tipos_de_console

    def definir_genero(self,tipos_de_genero):
        self.genero = tipos_de_genero

    meus_jogos = Jogos()
    meus_jogos.definir_console('Playstation')
    meus_jogos.definir_genero('Aventura')

    print ('console:', meus_jogos.console)
    print('genero:', meu_carro.genero)