a = float(input("Enter coefficient of x^2: "))
b = float(input("Enter coefficient of x: "))
c = float(input("Enter constant term: "))

print("discriminant")
d = (b**2) - (4*a*c)

if d >= 0:
    first_soln = (-b + (d**(1/2))) / (2*a)
    second_soln = (-b - (d**(1/2))) / (2*a)

    print(f"First solution: {first_soln}, Second solution: {second_soln}")

else:
    real_part = (-b / (2*a)) 
    imaginary_part = (abs(d)**(1/2)) / (2*a)
    print(f"First solution: {real_part} + {imaginary_part}j, Second solution: {real_part} - {imaginary_part}j")