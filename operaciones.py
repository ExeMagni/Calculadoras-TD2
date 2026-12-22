# """Programa para operaciones entre variables con formato por defecto BINario.
#
# Uso:
# - Ingrese asignaciones una por línea con la sintaxis `a=10110`.
# - Si desea otro formato, añada al final del número: `d` (decimal), `o` (octal), `h` (hex).
#  Ejemplos: `a=10110` (binario por defecto), `b=27d`, `c=3Eh`.
# - Deje una línea vacía para terminar las asignaciones.
# - Luego ingrese la(s) operación(es) tipo `d=a&c` (puede separar varias con `;`).
#  Cada asignación en la operación crea/actualiza la variable de la izquierda.
# """

def parse_value(val_str: str) -> int:
    """Parsea una cadena con posible sufijo de formato y devuelve el entero.
    Formatos: por defecto binario; sufijos: d (decimal), o (octal), h (hexadecimal).
    """
    s = val_str.strip()
    if not s:
        raise ValueError("Valor vacío")
    last = s[-1].lower()
    if last in ('d', 'o', 'h'):
        num = s[:-1]
        fmt = last
    else:
        num = s
        fmt = 'b'  # por defecto binario

    if num == '':
        raise ValueError(f"Número vacío en '{val_str}'")

    if fmt == 'd':
        return int(num, 10)
    if fmt == 'o':
        return int(num, 8)
    if fmt == 'h':
        return int(num, 16)
    # binario por defecto
    return int(num, 2)


def fmt_int(n: int) -> tuple:
    """Devuelve representaciones (dec, bin, oct, hex) como strings sin prefijos."""
    if n < 0:
        dec = str(n)
        b = '-' + bin(-n)[2:]
        o = '-' + oct(-n)[2:]
        h = '-' + hex(-n)[2:]
    else:
        dec = str(n)
        b = bin(n)[2:]
        o = oct(n)[2:]
        h = hex(n)[2:]
    return dec, b, o, h


def main():
    print("** Calculadoras TD2 **")
    print("* Calculadora para operaciones en Python *")
    print()
    print("Por defecto en binario. Añadir sufijo d/o/h para decimal/octal/hex.")
    print()
    print("Ingresa las variables (ej: a=10110). Para terminar, dejá la línea en blanco.")

    variable_dict = {}

    # Leer asignaciones
    while True:
        try:
            line = input().strip()
        except EOFError:
            break
        if line == '':
            break
        if '=' not in line:
            print(f"Ignorado (no contiene '='): '{line}'")
            continue
        name, val = map(str.strip, line.split('=', 1))
        if not name.isidentifier():
            print(f"Nombre de variable inválido: '{name}'")
            continue
        try:
            intval = parse_value(val)
        except Exception:
            # Si no es un literal numérico, intentar evaluarlo como expresión
            try:
                intval = eval(val, {}, variable_dict)
            except Exception as e:
                print(f"Error al parsear/ evaluar '{val}': {e}")
                continue
        try:
            intval = int(intval)
        except Exception:
            print(f"El valor evaluado no es entero: '{val}' -> {intval}")
            continue
        variable_dict[name] = intval
        dec, b, o, h = fmt_int(intval)
        print(f"Asignado {name} = {dec} (bin={b}, oct={o}, hex={h})")

    if not variable_dict:
        print("No se ingresaron variables. Saliendo.")
        return

    print("Variables actuales:")
    for k in sorted(variable_dict.keys()):
        dec, b, o, h = fmt_int(variable_dict[k])
        print(f" {k}: {dec} (b={b})")

    op_line = input(
        "Ingrese la operación a realizar (ej: d=a&c). Puede separar varias con ';': ").strip()
    ops = [s.strip() for s in op_line.split(';') if s.strip()]

    for op in ops:
        # soporta asignación: var = expr
        if '=' in op:
            target, expr = map(str.strip, op.split('=', 1))
            if not target.isidentifier():
                print(f"Nombre de variable objetivo inválido: '{target}'")
                continue
            try:
                # Evaluar la expresión usando solo las variables conocidas
                value = eval(expr, {}, variable_dict)
            except Exception as e:
                print(f"Error evaluando '{expr}': {e}")
                continue
            variable_dict[target] = int(value)
            dec, b, o, h = fmt_int(variable_dict[target])
            print(f"{target} = {dec} (bin={b}, oct={o}, hex={h})")
        else:
            # solo evaluar una expresión y mostrar resultado
            try:
                value = eval(op, {}, variable_dict)
            except Exception as e:
                print(f"Error evaluando '{op}': {e}")
                continue
            dec, b, o, h = fmt_int(int(value))
            print(f"Resultado: {dec} (bin={b}, oct={o}, hex={h})")


if __name__ == '__main__':
    main()
