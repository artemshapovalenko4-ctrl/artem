from formuls import square, v_cone, circle, trapezoid, cylinder, tricutnik, parallelogram, diamond
from utils import get_info, get_data_for_cone, get_data_for_circle, get_data_for_trapezoid, get_data_for_cylinder, get_data_for_tricutnik, get_data_for_parallelogram, get_data_for_diamond
print("Оберіть формулу для обчислення:")
print("1. Площа прямокутника")
print("2. Об'єм конуса")
print("3. Площа кола")
print("4. Площа трапеції")
print("5. Об'єм циліндра")
print("6. Площа трикутника")
print("7. Площа паралелограма")
print("8. Площа ромба")

choice = int(input("Введіть номер формули: "))
if choice == 1:
    n1,n2 = get_info()
    print(f"Площа:{square(n1,n2)}cm2")
elif choice == 2:
    r, h = get_data_for_cone()
    print(f"Об'єм: {v_cone(r, h)} см3")

elif choice == 3:
    r = get_data_for_circle()
    print(f"Площа кола: {circle(r)} см2")

elif choice == 4:
    a, b, h = get_data_for_trapezoid()
    print(f"Площа трапеції: {trapezoid(a, b, h)} см2")

elif choice == 5:
    r, h = get_data_for_cylinder()
    print(f"Об'єм циліндра: {cylinder(r, h)} см3")

elif choice == 6:
    a, b = get_data_for_tricutnik()
    print(f"Площа трикутника: {tricutnik(a, b)} см2")

elif choice == 7:
    a, h = get_data_for_parallelogram()
    print(f"Площа паралелограма: {parallelogram(a, h)} см2")

elif choice == 8:
    a, h = get_data_for_diamond()
    print(f"Площа ромба: {diamond(a, h)} см2")

else:
    print("Невірний вибір формули")