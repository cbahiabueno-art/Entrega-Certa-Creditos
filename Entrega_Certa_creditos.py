# Código do Bot Entrega Certa para Sistema de Créditos

class EntregaCerta:
    def __init__(self):
        self.creditos = 0  # Inicializa os créditos

    def adicionar_creditos(self, quantidade):
        """Adiciona uma certa quantidade de créditos ao usuário."""
        self.creditos += quantidade
        print(f"{quantidade} créditos adicionados. Total de créditos: {self.creditos}")

    def utilizar_creditos(self, quantidade):
        """Utiliza uma certa quantidade de créditos, se houver créditos suficientes."""
        if quantidade <= self.creditos:
            self.creditos -= quantidade
            print(f"{quantidade} créditos utilizados. Créditos restantes: {self.creditos}")
        else:
            print("Créditos insuficientes para realizar esta operação.")

    def consultar_creditos(self):
        """Consulta a quantidade de créditos disponíveis."""
        print(f"Créditos disponíveis: {self.creditos}")

# Exemplo de uso
if __name__ == '__main__':
    bot = EntregaCerta()
    bot.adicionar_creditos(10)
    bot.utilizar_creditos(3)
    bot.consultar_creditos()