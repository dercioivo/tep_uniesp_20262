
"""
Prova P1 - Tópicos Essenciais para Programação (parte Python)

INSTRUÇÕES
- Responda apenas nos locais indicados.
- Não altere o enunciado nem a função _testes.
"""

NOME = "Dércio Ivo Alves da Silva"
MATRICULA = "2026211510484"


# ---------------------------------------------------------------------------
# QUESTÃO 1
# ---------------------------------------------------------------------------

resposta_1 = """
O for é utilizado quando sabemos quantas vezes queremos repetir
um comando ou quando queremos percorrer uma sequência.

Exemplo:
for i in range(1, 4):
    print(i)

O while é utilizado quando queremos repetir comandos enquanto
uma condição for verdadeira.

Exemplo:
numero = 1
while numero <= 3:
    print(numero)
    numero += 1
"""


# ---------------------------------------------------------------------------
# PROBLEMA 1
# ---------------------------------------------------------------------------

def contar_palavras(texto):
    texto = texto.lower()

    for sinal in ".,;!?":
        texto = texto.replace(sinal, "")

    palavras = texto.split()
    contagem = {}

    for palavra in palavras:
        if palavra in contagem:
            contagem[palavra] += 1
        else:
            contagem[palavra] = 1

    return contagem


# ---------------------------------------------------------------------------
# TESTES (não altere esta parte)
# ---------------------------------------------------------------------------

def _testes():
    assert contar_palavras("Olá, mundo! Olá Python.") == {"olá": 2, "mundo": 1, "python": 1}, "Falhou: pontuação"
    assert contar_palavras("Sol sol SOL") == {"sol": 3}, "Falhou: maiúsculas e minúsculas"
    assert contar_palavras("a b a, b. a!") == {"a": 3, "b": 2}, "Falhou: contagem"
    assert contar_palavras("muitos    espaços   aqui") == {"muitos": 1, "espaços": 1, "aqui": 1}, "Falhou: espaços repetidos"
    assert contar_palavras("") == {}, "Falhou: texto vazio"
    print("Todos os testes passaram!")


if __name__ == "__main__":
    _testes()
