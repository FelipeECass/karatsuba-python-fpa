# Projeto Karatsuba

O **Karatsuba** é um projeto desenvolvido implementar o código base de Karatsuba em python e medir a complexidade desse código

## Execução:

### Passo 1: Executar o script

Execute o script principal:

```bash
python main.py <number1> <number2>
```

## Versão do Python

Este projeto foi desenvolvido na versão **3.13.2** do Python.

## Explicação das funções

### Arquivo: main.py

- **Objetivo:** Este arquivo principal configura e executa algoritmo base de karatsuba.
- **Descrição das funções:**

#### `karatsuba(p_x: int, p_y: int)`
- Executa o código de Karatsuba.
- **Parâmetros:**
  - `p_x`: Primeiro número que será múltiplicado
  - `p_y`: Segundo número que será múltiplicado
- **Retorno:**
  - Um inteiro que é a múltiplicação entre os dois números.

## Saída da Execução
22 * 44 = 968
Multiplicação Padrão: 968

## Análise da complexidade assintótica

Complexidade ciclomática (M): 3

Complexidade temporal:
Melhor caso: O(1)
Caso médio/pior caso: O(n^1.585)

Complexidade espacial: O(log n)

### Multiplicação utilizando o código de karatsuba

```
FirstNumber * SecondNumber = ResultMultiply
Multiplicação Padrão: ResultMultiplyOfDefaultMultiply

```