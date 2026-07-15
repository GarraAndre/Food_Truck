import sys
import os
from PySide6.QtWidgets import QApplication, QDialog, QLabel, QStyle, QVBoxLayout
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile

class MeuDialogo(QDialog):
    def __init__(self, pai=None, tipo="aviso", titulo="Aviso", texto_mensagem=""):
        super().__init__(pai)
        
        # 1. Configura a janela pai (QDialog) com as dimensões exatas do Designer
        self.setFixedSize(400, 168)
        self.setWindowTitle(titulo)
        
        # 2. CORREÇÃO: Cria o objeto QFile passando o caminho gerado pelo os.path
        loader = QUiLoader()
        caminho_string = os.path.join(os.path.dirname(__file__), "Mensagem.ui") # <--- Mudado para Mensagem.ui
        arquivo_ui = QFile(caminho_string) # <--- Agora o QFile recebe a string corretamente
        
        arquivo_ui.open(QFile.ReadOnly)
        self.ui = loader.load(arquivo_ui)
        arquivo_ui.close()
        
        # 3. SOLUÇÃO PRINCIPAL: Incorpora a interface dentro do QDialog usando um layout
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)  # Remove qualquer borda ou espaçamento externo
        layout.addWidget(self.ui)              # Preenche o QDialog perfeitamente com seu form
        
        # 4. Configura os textos dinâmicos acessando o widget interno
        self.ui.mensagem.setText(texto_mensagem)
        self.ui.mensagem.setWordWrap(True)
        
        # --- NOVO: CRIAÇÃO E CONFIGURAÇÃO DO ÍCONE DINÂMICO ---
        self.label_icone = QLabel(self.ui)
        self.label_icone.setGeometry(25, 15, 50, 50) 
        self.label_icone.setScaledContents(True)      
        
        # 5. Aplica a estilização da borda e define o ícone com base no tipo
        estilo_sistema = QApplication.style()
        
        if tipo == "erro":
            self.setStyleSheet("#Dialog { border-top: 4px solid #FF4D4D; }")
            icone = estilo_sistema.standardIcon(QStyle.SP_MessageBoxCritical)
            self.label_icone.setPixmap(icone.pixmap(50, 50))
            
        elif tipo == "aviso":
            self.setStyleSheet("#Dialog { border-top: 4px solid #F4C454; }")
            icone = estilo_sistema.standardIcon(QStyle.SP_MessageBoxWarning)
            self.label_icone.setPixmap(icone.pixmap(50, 50))
            self.ui.cancelar.hide()
            
        elif tipo == "sucesso":
            self.setStyleSheet("#Dialog { border-top: 4px solid #7AD694; }")
            icone = estilo_sistema.standardIcon(QStyle.SP_DialogApplyButton)
            self.label_icone.setPixmap(icone.pixmap(50, 50))
            self.ui.cancelar.hide()
        
        # 6. Conecta os cliques dos botões nativos do seu XML
        self.ui.confirmar.clicked.connect(self.accept)
        self.ui.cancelar.clicked.connect(self.reject)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    dialogo = MeuDialogo(None, "aviso", "Campo Obrigatório", "Por favor, digite o nome do usuário!")
    dialogo.exec()



