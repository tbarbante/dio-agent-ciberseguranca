"""Login de laboratório — versão VULNERÁVEL a SQL Injection.

Uso exclusivamente educacional, em ambiente local e controlado.
O problema: a consulta SQL é montada concatenando o que a pessoa
digitou. Quem controla a entrada controla parte do comando SQL.
"""

import sqlite3

conexao = sqlite3.connect(":memory:")
conexao.execute("CREATE TABLE usuarios (nome TEXT, senha TEXT)")
conexao.execute("INSERT INTO usuarios VALUES ('admin', 'senha-forte-123')")
conexao.execute("INSERT INTO usuarios VALUES ('thiago', 'minha-senha')")
conexao.commit()


def login(nome: str, senha: str) -> bool:
    # VULNERÁVEL: entrada do usuário entra direto no texto do SQL.
    consulta = (
        f"SELECT * FROM usuarios WHERE nome = '{nome}' "
        f"AND senha = '{senha}'"
    )
    resultado = conexao.execute(consulta).fetchone()
    return resultado is not None


if __name__ == "__main__":
    print("Login correto:", login("thiago", "minha-senha"))
    print("Senha errada:", login("thiago", "errada"))
    # Em laboratório, uma entrada maliciosa no campo nome consegue
    # alterar a lógica da consulta e autenticar sem saber a senha.
    # É exatamente isso que a análise da skill identifica e corrige.
