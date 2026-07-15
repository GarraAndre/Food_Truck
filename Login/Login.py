import sys
import os
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile

# Importa a classe do arquivo Mensagem.py que criamos antes
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from Aviso.Mensagem import MeuDialogo

class MeuAplicativo(QMainWindow):
    def __init__(self):
        super().__init__()
        loader = QUiLoader()
        # 1. Carrega o arquivo visual que você desenhou no Designer
         # --- AJUSTE DO CAMINHO DO UI ---
        # Garante que o Python encontre o arquivo Login.ui na pasta correta
        caminho_ui = os.path.join(os.path.dirname(__file__), "Login.ui")
        arquivo_ui = QFile(caminho_ui)
        arquivo_ui.open(QFile.ReadOnly)
        self.ui = loader.load(arquivo_ui)
        arquivo_ui.close()
        
        # 2. Configura a janela principal para exibir a interface carregada
        self.setCentralWidget(self.ui)
        self.setWindowTitle("Bem vindo, sistema gestão")
        self.setFixedSize(1175, 589)
        
        # 3. Conecta o clique do botão à função que criamos abaixo
        self.ui.Entrar.clicked.connect(self.processar_texto)

    def processar_texto(self):
        # Captura o que o usuário digitou no campo de texto
        usuario_digitado = self.ui.usuario.text()
        senha_digitado = self.ui.senha.text()

        # Onde a mágica acontece: substituição do aviso antigo pelo seu diálogo personalizado
        if not usuario_digitado:
            # 1. Cria a instância passando os parâmetros (pai, tipo, título, mensagem)
            alerta = MeuDialogo(
                pai=self, 
                tipo="aviso", 
                titulo="Campo Obrigatório", 
                texto_mensagem="Por favor, digite o nome do usuário!"
            )
            # 2. Abre a janela de forma modal (trava a tela de trás até o usuário clicar em OK)
            alerta.exec()
            
            # 3. Correção do foco no campo de texto correto da interface
            self.ui.usuario.setFocus()
            return
        if not senha_digitado:
            alerta = MeuDialogo(
                pai=self,
                tipo="aviso",
                titulo="Campo Obrigátorio",
                texto_mensagem="Digite uma senha válida!"
            )
            alerta.exec()
            self.ui.senha.setFocus()
        # Altera o texto do Label para exibir uma mensagem personalizada
        mensagem = f"Olá, {usuario_digitado} e {senha_digitado}! Funcionou!"
        print(mensagem)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    janela = MeuAplicativo()
    janela.show()
    sys.exit(app.exec())
