def _read_number(prompt, convert):
    while True:
        try:
            return convert(input(prompt))
        except ValueError:
            print("Будь ласка, введіть число.")


def get_info():
    n1 = _read_number("Введіть перше число:", int)
    n2 = _read_number("Введіть друге число:", int)
    return n1,n2

def get_data_for_cone():
    r = _read_number("Радіус: ", float)
    h = _read_number("Висота: ", float)
    return r,h

def get_data_for_circle():
    r = _read_number("Радіус: ", float)
    return r

def get_data_for_trapezoid():
    a = _read_number("Введіть першу основу: ", float)
    b = _read_number("Введіть другу основу: ", float)
    h = _read_number("Введіть висоту: ", float)
    return a,b,h

def get_data_for_cylinder():
    r = _read_number("Радіус: ", float)
    h = _read_number("Висота: ", float)
    return r,h

def get_data_for_tricutnik():
    a = _read_number("Введіть першу сторону: ", float)
    b = _read_number("Введіть другу сторону: ", float)
    return a,b

def get_data_for_parallelogram():
    a = _read_number("Введіть сторону: ", float)
    h = _read_number("Введіть висоту: ", float)
    return a,h

def get_data_for_diamond():
    a = _read_number("Введіть сторону: ", float)
    h = _read_number("Введіть висоту: ", float)
    return a,h