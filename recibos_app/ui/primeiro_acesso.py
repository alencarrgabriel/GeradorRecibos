from PySide6.QtWidgets import (
    QDialog,
    QDialogButtonBox,
    QFormLayout,
    QLabel,
    QLineEdit,
    QMessageBox,
    QVBoxLayout,
)

from data.repositories.sqlite_usuario_repo import create_usuario, list_usuarios

TAMANHO_MINIMO = 8


def validar(usuario, senha, repetida):
    """Devolve a mensagem de erro, ou None se estiver tudo certo."""
    if not usuario:
        return "Informe o nome de usuário."
    if len(senha) < TAMANHO_MINIMO:
        return f"A senha precisa ter pelo menos {TAMANHO_MINIMO} caracteres."
    if senha.lower() == usuario.lower():
        return "A senha não pode ser igual ao nome de usuário."
    if senha != repetida:
        return "As senhas não são iguais."
    return None


class PrimeiroAcessoDialog(QDialog):
    """Cria o administrador na primeira execução. Não existe senha padrão."""

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Primeiro acesso")
        self.setMinimumWidth(420)

        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("Crie o usuário administrador do sistema."))

        form = QFormLayout()
        self.usuario = QLineEdit("admin")
        self.senha = QLineEdit()
        self.senha.setEchoMode(QLineEdit.Password)
        self.repetida = QLineEdit()
        self.repetida.setEchoMode(QLineEdit.Password)
        form.addRow("Usuário", self.usuario)
        form.addRow("Senha", self.senha)
        form.addRow("Repita a senha", self.repetida)
        layout.addLayout(form)

        botoes = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        botoes.accepted.connect(self._criar)
        botoes.rejected.connect(self.reject)
        layout.addWidget(botoes)

    def _criar(self):
        # O login também remove espaços do começo e do fim.
        usuario = self.usuario.text().strip()
        senha = self.senha.text().strip()
        erro = validar(usuario, senha, self.repetida.text().strip())
        if erro:
            QMessageBox.warning(self, "Validação", erro)
            return
        create_usuario(usuario, senha, True)
        self.accept()


def garantir_administrador():
    """Se ainda não há usuários, pede a criação do administrador.

    Devolve False se a pessoa cancelar.
    """
    if list_usuarios(ativos_apenas=False):
        return True
    return PrimeiroAcessoDialog().exec() == QDialog.Accepted
