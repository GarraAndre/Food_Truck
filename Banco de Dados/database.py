import mysql.connector
from mysql.connector import Error

class ConexaoBanco:
    def __init__(self):
        # Configure aqui os dados do seu servidor MySQL
        self.config = {
            'host': 'localhost',
            'user': 'root',
            'password': '8011',
            'database': 'ERP_Teste'
        }
        self.conexao = None
        self.cursor = None

    def __enter__(self):
        """Abre a conexão e o cursor automaticamente ao usar 'with'."""
        try:
            self.conexao = mysql.connector.connect(**self.config)
            if self.conexao.is_connected():
                self.cursor = self.conexao.cursor(dictionary=True) # Retorna linhas como dicionários
                return self
        except Error as e:
            print(f"Erro ao conectar ao MySQL: {e}")
            raise e

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Fecha o cursor e a conexão automaticamente ao sair do bloco 'with'."""
        if self.cursor:
            self.cursor.close()
        if self.conexao and self.conexao.is_connected():
            self.conexao.close()
