import soma
import subtrai
import multiplica
import divide

def main():
    try:
        x = float(input("Digite o primeiro número real: "))
        y = float(input("Digite o segundo número real: "))
    except ValueError:
        print("Entrada inválida. Informe números reais válidos.")
        return

    op = input("Digite o operando (+, -, *, /): ").strip()

    try:
        if op == "+":
            res = soma.somaf(x, y)
        elif op == "-":
            res = subtrai.subtraif(x, y)
        elif op == "*":
            res = multiplica.multiplicaf(x, y)
        elif op == "/":
            res = divide.dividef(x, y)
        else:
            print("Operador inválido. Use +, -, * ou /.")
            return

        print(f"Resultado: {res}")
    except ZeroDivisionError as e:
        print(f"Erro: {e}")


if __name__ == '__main__':
    main()
