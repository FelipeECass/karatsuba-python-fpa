import sys

def karatsuba(p_x: int, p_y: int) -> int:
    if p_x < 10 or p_y < 10:
        return p_x * p_y

    v_numberMax = max(len(str(p_x)), len(str(p_y)))
    v_numberDivide = v_numberMax // 2
    v_highNumberX, v_lowerNumberX = divmod(p_x, 10**v_numberDivide)
    v_highNumberY, v_lowNumberY = divmod(p_y, 10**v_numberDivide)

    v_firstResult = karatsuba(v_lowerNumberX, v_lowNumberY)
    v_secondResult = karatsuba((v_lowerNumberX + v_highNumberX), (v_lowNumberY + v_highNumberY))
    v_thirdResult = karatsuba(v_highNumberX, v_highNumberY)
    return (v_thirdResult * 10**(2*v_numberDivide)) + ((v_secondResult - v_thirdResult - v_firstResult) * 10**v_numberDivide) + v_firstResult

if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(1)

    v_firstNumber = int(sys.argv[1])
    v_secondNumber = int(sys.argv[2])

    v_result = karatsuba(v_firstNumber, v_secondNumber)

    print(f"{v_firstNumber} * {v_secondNumber} = {v_result}")
    print("Multiplicação Padrão:", v_firstNumber * v_secondNumber)