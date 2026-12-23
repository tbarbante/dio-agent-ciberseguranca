"""Login de laboratório — versão CORRIGIDA com consulta parametrizada.

A correção: o SQL tem marcadores (?) e os valores vão separados,
como parâmetros. O banco trata a entrada sempre como dado, nunca
como parte do comando — a classe SQL Injection deixa de existir.
"""

import sqlite3

conexao = sqlite3.connect(":memory:")
conexao.execute("CREATE TABLE usuarios (nome TEXT, senha TEXT)")
conexao.execute("INSERT INTO usuarios VALUES ('admin', 'senha-forte-123')")
conexao.execute("INSERT INTO usuarios VALUES ('thiago', 'minha-senha')")
conexao.commit()


def login(nome: str, senha: str) -> bool:
    # CORRIGIDO: consulta parametrizada (prepared statement).
    consulta = "SELECT * FROM usuarios WHERE nome = ? AND senha = ?"
    resultado = conexao.execute(consulta, (nome, senha)).fetchone()
    return resultado is not None


if __name__ == "__main__":
    print("Login correto:", login("thiago", "minha-senha"))
    print("Senha errada:", login("thiago", "errada"))
    # A mesma entrada maliciosa que quebrava a versão vulnerável
    # agora é tratada como texto comum e não autentica ninguém.
