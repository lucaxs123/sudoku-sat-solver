
# Sudoku Solver — Lógica para Computação

## Sobre o projeto

Projeto acadêmico que demonstra a aplicação da lógica
proposicional na resolução do Sudoku, utilizando cláusulas
na Forma Normal Conjuntiva (CNF) e o SAT Solver Glucose4.

## Tecnologias utilizadas

- Python
- Tkinter
- Python-SAT
- Glucose4
- unittest

## Funcionalidades

- Tabuleiro interativo 9x9.
- Validação dos números inseridos.
- Proteção das pistas originais.
- Verificação das respostas sem revelar a solução.
- Respostas corretas destacadas em verde.
- Respostas incorretas destacadas em vermelho.
- Limpeza individual das células.
- Reinicialização do desafio.
- Navegação pelas setas do teclado.
- Exibição do resultado SAT ou UNSAT.
- Exibição do tempo de execução.
- Exibição da quantidade de variáveis e cláusulas CNF.

## Fundamentação lógica

O Sudoku é representado por 729 variáveis proposicionais
e 11.745 cláusulas CNF base.

As restrições garantem que:

- Cada célula possui exatamente um número.
- Cada linha possui números distintos.
- Cada coluna possui números distintos.
- Cada quadrante 3x3 possui números distintos.
- Os números iniciais são preservados.

SAT indica que existe uma solução compatível com
os números fornecidos.

UNSAT indica que não existe uma solução compatível
com as restrições fornecidas.

## Instalação

É necessário possuir Python e Tkinter instalados.

Crie um ambiente virtual:

    python -m venv .venv

Ativação no Linux (Bash):

    source .venv/bin/activate

Ativação no Linux (Fish):

    source .venv/bin/activate.fish

Ativação no Windows (PowerShell):

    .venv\Scripts\Activate.ps1

Instale as dependências:

    python -m pip install -r requirements.txt

## Execução

    python interface.py

## Testes automatizados

    python -m unittest test_solver -v

## Divisão de responsabilidades

### Integrante 1 — Modelagem lógica e Solver

Responsável pela representação proposicional, construção
das cláusulas CNF, integração com Glucose4 e interpretação
dos resultados.

### Integrante 2 — Interface gráfica e integração

Responsável pela interface Tkinter, interação com o usuário,
validação das entradas, apresentação dos resultados,
integração com o solver e testes de integração.
