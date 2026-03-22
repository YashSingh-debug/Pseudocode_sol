# ============================================================
# Pseudocode to Python - All 94 Codes
# ============================================================


# ── Code 1: Square and Cube ──────────────────────────────────
def code1():
    x = int(input("Enter a number: "))
    sqr = x * x
    cube = x * x * x
    print(sqr)
    print(cube)


# ── Code 2: Increment ────────────────────────────────────────
def code2():
    x = 5
    x += 1
    print(x)


# ── Code 3: Decrement ────────────────────────────────────────
def code3():
    y = 6
    y -= 1
    print(y)


# ── Code 4: Area and Circumference of Circle ─────────────────
def code4():
    r = int(input("Enter radius: "))
    PI = 3.14
    ar = PI * r * r
    cr = 2 * PI * r
    print(ar)
    print(cr)


# ── Code 5: Bitwise AND and OR ───────────────────────────────
def code5():
    x = 9
    y = 2
    z = 6
    a = x & y | z
    print(a)


# ── Code 6: If x >= 5 ────────────────────────────────────────
def code6():
    x = int(input("Enter a number: "))
    if x >= 5:
        print("x is greater than or equal to 5")


# ── Code 7: If-Else x >= 5 ───────────────────────────────────
def code7():
    x = int(input("Enter a number: "))
    if x >= 5:
        print("x is greater than or equal to 5")
    else:
        print("x is less than 5")


# ── Code 8: Even or Odd ──────────────────────────────────────
def code8():
    x = int(input("Enter a number: "))
    if x % 2 == 0:
        print("EVEN")
    else:
        print("ODD")


# ── Code 9: Positive or Negative ─────────────────────────────
def code9():
    num = int(input("Enter a number: "))
    if num >= 0:
        print("POSITIVE")
    else:
        print("NEGATIVE")


# ── Code 10: Greater of Two Numbers ──────────────────────────
def code10():
    num1 = int(input("Enter num1: "))
    num2 = int(input("Enter num2: "))
    if num1 > num2:
        print("num1 is greater")
    else:
        print("num2 is greater")


# ── Code 11: Grade Calculator ────────────────────────────────
def code11():
    cn = int(input("CN marks: "))
    cd = int(input("CD marks: "))
    pm = int(input("PM marks: "))
    dbms = int(input("DBMS marks: "))
    ml = int(input("ML marks: "))
    per = (cn + cd + pm + dbms + ml) / 5
    if per >= 90:
        print("A+")
    elif per >= 80:
        print("A")
    elif per >= 70:
        print("B+")
    elif per >= 60:
        print("B")
    elif per >= 50:
        print("C")
    elif per >= 40:
        print("D")
    else:
        print("F")


# ── Code 12: Quadrant Finder ─────────────────────────────────
def code12():
    x = int(input("Enter x: "))
    y = int(input("Enter y: "))
    if x > 0 and y > 0:
        print("First")
    elif x < 0 and y > 0:
        print("Second")
    elif x < 0 and y < 0:
        print("Third")
    elif x > 0 and y < 0:
        print("Fourth")
    else:
        print("Origin")


# ── Code 13: Login (Nested If) ───────────────────────────────
def code13():
    Uid = input("Enter User ID: ")
    pass_val = input("Enter Password: ")
    if Uid == "TIT":
        if pass_val == "TIT":
            print("Welcome")
        else:
            print("Invalid Password")
    else:
        print("Invalid Uid")


# ── Code 14: Login (AND condition) ───────────────────────────
def code14():
    Uid = input("Enter User ID: ")
    pass_val = input("Enter Password: ")
    if Uid == "TIT" and pass_val == "TIT":
        print("Welcome")
    else:
        print("Invalid Uid")


# ── Code 15: Match-Case (Switch) ─────────────────────────────
def code15():
    x = int(input("Enter 1-4: "))
    match x:
        case 1:
            print("One")
        case 2:
            print("Two")
        case 3:
            print("Three")
        case 4:
            print("Four")
        case _:
            print("Wrong")


# ── Code 16: Repeat-Until (Do-While style) ───────────────────
def code16():
    i = 1
    while True:
        print(i)
        i += 1
        if i > 10:
            break


# ── Code 17: While Loop 1 to 10 ──────────────────────────────
def code17():
    i = 1
    while i <= 10:
        print(i)
        i += 1


# ── Code 18: Multiplication Table ────────────────────────────
def code18():
    num = int(input("Enter a number: "))
    i = 1
    while i <= 10:
        print(num * i)
        i += 1


# ── Code 19: For Loop 1 to 10 ────────────────────────────────
def code19():
    for i in range(1, 11):
        print(i)


# ── Code 20: Multiplication Table (For Loop) ─────────────────
def code20():
    i = int(input("Enter a number: "))
    for j in range(1, 11):
        print(j * i)


# ── Code 21: For Loop with Mod and Arithmetic ────────────────
def code21():
    q = 13
    for p in range(1, 5):
        r = q % p
        p = p + 5
        q = p + r
    r = q / 5
    print(q)
    print(r)


# ── Code 22: Sum of 1 to N ────────────────────────────────────
def code22():
    num = int(input("Enter n: "))
    sum_val = 0
    for i in range(1, num + 1):
        sum_val += i
    print(sum_val)


# ── Code 23: Sum of Squares ───────────────────────────────────
def code23():
    num = int(input("Enter n: "))
    sum_val = 0
    for i in range(1, num + 1):
        sum_val += i * i
    print(sum_val)


# ── Code 24: Factorial (For Loop, Reverse) ───────────────────
def code24():
    num = int(input("Enter a number: "))
    fact = 1
    for i in range(num, 0, -1):
        fact *= i
    print(fact)


# ── Code 25: Factorial (While Loop) ──────────────────────────
def code25():
    num = int(input("Enter a number: "))
    fact = 1
    i = num
    while i > 0:
        fact *= i
        i -= 1
    print(fact)


# ── Code 26: Reverse a Number ────────────────────────────────
def code26():
    num = int(input("Enter a number: "))
    b = 0
    while num > 0:
        a = num % 10
        b = b * 10 + a
        num = num // 10
    print(b)


# ── Code 27: Palindrome Check ────────────────────────────────
def code27():
    num = int(input("Enter a number: "))
    n = num
    b = 0
    while num > 0:
        a = num % 10
        b = b * 10 + a
        num = num // 10
    if b == n:
        print("Palindrome")
    else:
        print("Not Palindrome")


# ── Code 28: Armstrong Number ────────────────────────────────
def code28():
    num = int(input("Enter a number: "))
    n = num
    b = 0
    while num > 0:
        a = num % 10
        b = b + (a * a * a)
        num = num // 10
    if b == n:
        print("Armstrong Number")
    else:
        print("Not Armstrong Number")


# ── Code 29: Sum of Digits ────────────────────────────────────
def code29():
    num = int(input("Enter a number: "))
    b = 0
    while num > 0:
        a = num % 10
        b = b + a
        num = num // 10
    print(b)


# ── Code 30: Digit Present in Number ─────────────────────────
def code30():
    num = int(input("Enter number: "))
    d = int(input("Enter digit to find: "))
    found = False
    while num > 0:
        a = num % 10
        if a == d:
            found = True
            break
        num = num // 10
    if found:
        print("PRESENT")
    else:
        print("NOT")


# ── Code 31: Count Digit Occurrences ─────────────────────────
def code31():
    num = int(input("Enter number: "))
    d = int(input("Enter digit: "))
    cnt = 0
    while num > 0:
        a = num % 10
        if a == d:
            cnt += 1
        num = num // 10
    print(cnt)


# ── Code 32: Bitwise with Conditionals ───────────────────────
def code32():
    p, q, r = 6, 3, 5
    q = 1 + r
    q = 5 + q
    if 5 < r or (p + r) > (r - p):
        p = (9 & 7) + p
        q = 5 + q
    print(p + q + r)


# ── Code 33: If-Else Arithmetic ───────────────────────────────
def code33():
    x, y, z = 10, 16, 3
    if x > y:
        x = 2 * y
    else:
        y = x // 2
    if z > y:
        z = 2 * y
    else:
        y = z // 2
    print(x + y + z)


# ── Code 34: Variable Swap via Conditions ─────────────────────
def code34():
    x, y, z = 8, 6, 4
    if x > y:
        x = y
    else:
        y = x
    if z > y:
        x = y
    else:
        y = z
    print(x + y + z)


# ── Code 35: Condition on Multiple Variables ──────────────────
def code35():
    p = int(input("Enter p: "))
    q = int(input("Enter q: "))
    r = int(input("Enter r: "))
    sum_val = int(input("Enter sum: "))
    if p != 0 and sum_val == 11 and q == 4 and r != 0:
        print("Success")
    else:
        print("Fail")


# ── Code 36: If-Else Chain (x,y,z = 10,16,3) ─────────────────
def code36():
    x, y, z = 10, 16, 3
    if x > y:
        x = y
    else:
        y = x
    if z > y:
        x = y
    else:
        y = z
    print(x + y + z)


# ── Code 37: Bitwise AND and OR ───────────────────────────────
def code37():
    x, y, z = 9, 2, 6
    a = x & y | z
    print(a)


# ── Code 38: While with Mod Sum ───────────────────────────────
def code38():
    a, b, c, e = 50, 3, 3, 0
    while c > 0:
        d = a % b
        e = e + d + a
        c = c - 1
    print(e)


# ── Code 39: Sum 1 to 100 ─────────────────────────────────────
def code39():
    x = 0
    n = 1
    while n <= 100:
        x = x + n
        n = n + 1
    print(x)


# ── Code 40: For Loop with Break ──────────────────────────────
def code40():
    p, q, r = 0, 2, 9
    r = 7 + p
    q = q + r
    for r in range(4, 8):
        p = (p + p) & q
        if (p + q) < (r - q) or 8 < q:
            p = (p + 2) + q
            break
    print(p + q)


# ── Code 41: While with Mod Condition ─────────────────────────
def code41():
    a = 2
    b = 50
    while b > 0:
        a = (b % 2) + a
        if a % 3 == 0:
            print(a)
        else:
            print(b - 1)
        b = b // 5
        a = a + 1


# ── Code 42: For Loop with Continue/Break ─────────────────────
def code42():
    a, b, c = 7, 10, 9
    for c in range(3, 5):
        a = b
        if (b - a + c) < (c + b):
            continue
        else:
            break
        a = (5 + 6) ** c
    print(a + b)


# ── Code 43: For Loop Accumulator ─────────────────────────────
def code43():
    b = 4
    c = 5
    for a in range(2, 5):
        print(c)
        b = b - 1
        c = c + b


# ── Code 44: Running Sum in For Loop ──────────────────────────
def code44():
    b = 0
    c = 0
    for a in range(1, 6):
        print(c)
        b = b + 1
        c = c + b


# ── Code 45: Right-Shift Loop ─────────────────────────────────
def code45():
    value = 32
    n = 1
    while value >= n:
        value = value >> 1
    print(value)


# ── Code 46: Do-While Style Loop ──────────────────────────────
def code46():
    x = 4
    y = 8
    while True:
        print(x)
        x = x + y + 1
        if not (x < 15):
            break


# ── Code 47: Integer Division and Bit Shift ───────────────────
def code47():
    c = 12
    b = 4
    a = c // b
    c = b >> a
    print(c)


# ── Code 48: Bitwise S expression ────────────────────────────
def code48():
    p, q, r = 4, 3, 1
    s = (p & q) | (r + 1)
    print(s)


# ── Code 49: For Loop with Running Sum ────────────────────────
def code49():
    b, c = 10, 11
    a = b - c
    for c_loop in range(2, a + 1):
        b = b + c_loop + 10
        b = b // 2
    c = a + b + c
    print(a, b, c)


# ── Code 50: Nested If with Pow ───────────────────────────────
def code50():
    q, p, r = 30, 10, 20
    if r > (r + p):
        q = 1
    else:
        p = p - 2
        r = r - 2
    if r > (r + p) % 11:
        q = pow(p, 5)
    else:
        p = p + 2
    print(p, q, r)


# ── Code 51: Conditional Sum ──────────────────────────────────
def code51():
    p = 6
    q = 4
    r = 4
    r = (r + p) + q
    if (q + p) < (10 - q):
        r = 12 + q
        p = r + r
        q = (q + 4) + r
    print(p + q + r)


# ── Code 52: Bitwise Power Condition ──────────────────────────
def code52():
    p, q, r = 4, 6, 5
    if (r ** q) & (7 ** r) > (q ** r):
        p = p + q
    print(p + q + r)


# ── Code 53: Array Literal ────────────────────────────────────
def code53():
    a = [10, 20, 30, 40, 50]
    print(a)


# ── Code 54: Array Input and Output ───────────────────────────
def code54():
    a = [0] * 5
    for i in range(5):
        a[i] = int(input(f"Enter value for a[{i}]: "))
    for i in range(5):
        print(a[i])


# ── Code 55: Array Sum ────────────────────────────────────────
def code55():
    a = [0] * 5
    total_sum = 0
    for i in range(5):
        a[i] = int(input(f"Enter value for a[{i}]: "))
    for i in range(5):
        total_sum = total_sum + a[i]
        print(a[i])
    print("Final Sum:", total_sum)


# ── Code 56: Maximum in Array ─────────────────────────────────
def code56():
    a = [0] * 5
    for i in range(5):
        a[i] = int(input(f"Enter value for a[{i}]: "))
    max_val = a[0]
    for i in range(5):
        if a[i] > max_val:
            max_val = a[i]
    print("The maximum value is:", max_val)


# ── Code 57: Minimum in Array ─────────────────────────────────
def code57():
    a = [0] * 10
    for i in range(10):
        a[i] = int(input(f"Enter value for a[{i}]: "))
    min_val = a[0]
    for i in range(10):
        if a[i] < min_val:
            min_val = a[i]
    print("The minimum value is:", min_val)


# ── Code 58: 2D Array Input/Output ───────────────────────────
def code58():
    x = [[0 for c in range(2)] for r in range(2)]
    for r in range(2):
        for c in range(2):
            x[r][c] = int(input(f"Enter value for x[{r}][{c}]: "))
    for r in range(2):
        for c in range(2):
            print(x[r][c], end=" ")
        print()


# ── Code 59: 2D Array Sum ─────────────────────────────────────
def code59():
    x = [[0 for c in range(2)] for r in range(2)]
    total_sum = 0
    for r in range(2):
        for c in range(2):
            x[r][c] = int(input(f"Enter value for x[{r}][{c}]: "))
    for r in range(2):
        for c in range(2):
            total_sum += x[r][c]
    print("The total sum is:", total_sum)


# ── Code 60: Count Even/Odd in 3x3 Matrix ────────────────────
def code60():
    x = [[0 for c in range(3)] for r in range(3)]
    even_count = 0
    odd_count = 0
    for r in range(3):
        for c in range(3):
            x[r][c] = int(input(f"Enter value for x[{r}][{c}]: "))
    for r in range(3):
        for c in range(3):
            if x[r][c] % 2 == 0:
                even_count += 1
            else:
                odd_count += 1
    print("Even:", even_count)
    print("Odd:", odd_count)


# ── Code 61: Matrix Addition ──────────────────────────────────
def code61():
    x = [[0 for c in range(3)] for r in range(3)]
    y = [[0 for c in range(3)] for r in range(3)]
    z = [[0 for c in range(3)] for r in range(3)]
    for r in range(3):
        for c in range(3):
            x[r][c] = int(input(f"Enter x[{r}][{c}]: "))
            y[r][c] = int(input(f"Enter y[{r}][{c}]: "))
    for r in range(3):
        for c in range(3):
            z[r][c] = x[r][c] + y[r][c]
    for r in range(3):
        for c in range(3):
            print(z[r][c], end=" ")
        print()


# ── Code 62: Matrix Subtraction ───────────────────────────────
def code62():
    x = [[0 for c in range(3)] for r in range(3)]
    y = [[0 for c in range(3)] for r in range(3)]
    z = [[0 for c in range(3)] for r in range(3)]
    for r in range(3):
        for c in range(3):
            x[r][c] = int(input(f"Enter x[{r}][{c}]: "))
            y[r][c] = int(input(f"Enter y[{r}][{c}]: "))
    for r in range(3):
        for c in range(3):
            z[r][c] = x[r][c] - y[r][c]
    for r in range(3):
        for c in range(3):
            print(z[r][c], end=" ")
        print()


# ── Code 63: Procedure add (returns value) ───────────────────
def add_63(x, y):
    return x + y

def code63():
    result = add_63(12, 3)
    print(result)


# ── Code 64: Function add ─────────────────────────────────────
def add_64(x, y):
    return x + y

def code64():
    result = add_64(27, 29)
    print(result)


# ── Code 65: Procedure Simple Interest (with params) ─────────
def simInt_65(p, r, t):
    si = (p * r * t) / 100
    print(si)

def code65():
    simInt_65(1000, 2.3, 1.2)


# ── Code 66: Procedure Simple Interest (local vars) ──────────
def simInt_66(p, r, t):
    si = (p * r * t) / 100
    print(si)

def code66():
    simInt_66(1000, 2.3, 1.2)


# ── Code 67: Procedure Cube ───────────────────────────────────
def cube_67(x):
    c = x * x * x
    print(c)

def code67():
    cube_67(3)


# ── Code 68: Procedure Area of Triangle ──────────────────────
def artri_68(b, h):
    area = 0.5 * b * h
    print(area)

def code68():
    artri_68(3, 5)


# ── Code 69: Procedure Max Element ───────────────────────────
def mxelm_69(a, b):
    if a > b:
        print(f"Max is {a}")
    else:
        print(f"Max is {b}")

def code69():
    mxelm_69(1, 8)


# ── Code 70: Function Simple Interest (returns value) ─────────
def simInt_70(p, r, t):
    si = (p * r * t) / 100
    return si

def code70():
    print(simInt_70(12000, 8.9, 1.2))


# ── Code 71: Function Cube (returns value) ────────────────────
def cube_71(x):
    c = x * x * x
    return c

def code71():
    print(cube_71(3))


# ── Code 72: Function add (returns a+b) ───────────────────────
def add_72(a, b):
    return a + b

def code72():
    print(add_72(27, 8))


# ── Code 73: Function Area of Circle ──────────────────────────
def area_73(r):
    return 3.14 * r * r

def code73():
    print(area_73(6))


# ── Code 74: Function Area of Triangle ───────────────────────
def AriTri_74(b, h):
    area = 0.5 * b * h
    return area

def code74():
    print(AriTri_74(20, 20))


# ── Code 75: Function Max of Two ──────────────────────────────
def max_75(x, y):
    if x > y:
        return x
    else:
        return y

def code75():
    print(max_75(27, 29))


# ── Code 76: Function Absolute Value (returns) ────────────────
def absVal_76(a):
    if a > 0:
        return a
    else:
        return -a

def code76():
    print(absVal_76(1))
    print(absVal_76(-8))


# ── Code 77: Procedure Absolute Value (prints) ────────────────
def absVal_77(a):
    if a > 0:
        print(a)
    else:
        print(-a)

def code77():
    absVal_77(5)
    absVal_77(-5)


# ── Code 78: Procedure Area of Circle ────────────────────────
def arcir_78(r):
    area = 3.14 * r * r
    print(area)

def code78():
    arcir_78(5)


# ── Code 79: Function Factorial (For Loop) ────────────────────
def factorial_79(n):
    fact = 1
    for i in range(n, 1, -1):
        fact = fact * i
    return fact

def code79():
    print(factorial_79(5))


# ── Code 80: Procedure Factorial (prints) ─────────────────────
def factorial_80(n):
    fact = 1
    for i in range(n, 1, -1):
        fact = fact * i
    print(fact)

def code80():
    factorial_80(4)


# ── Code 81: Function funn (a=9, b=7, c=20) ──────────────────
def funn_81(a, b, c):
    if (a + c) < (b - a):
        c = 4 + b
        b = (c + c) + b
    else:
        c = (a + 3) ^ a
        c = (10 & 8) + b
    return a + b + c

def code81():
    print(funn_81(9, 7, 20))


# ── Code 82: Function funn (a=9, b=7) ────────────────────────
def funn_82(a, b):
    c = 2
    b = b % c
    a = a % c
    return a + b

def code82():
    print(funn_82(9, 7))


# ── Code 83: Function funn (a=6, b=9, c=2) ───────────────────
def funn_83(a, b, c):
    for c in range(4, 9):
        a = (a + 11) + b
        c = (c + 3) + b
    b = (5 + 10) + a
    a = (10 + 8) + a
    for c in range(2, 6):
        a = (10 + 2) + a
        b = (3 + 4) + a
    return a + b

def code83():
    print(funn_83(6, 9, 2))


# ── Code 84: Function Sum of Series sos(n) ───────────────────
def sos_84(n):
    sum_val = 0
    for i in range(1, n + 1):
        sum_val = sum_val + i
    return sum_val

def code84():
    print(sos_84(5))


# ── Code 85: Function Sum of Reciprocals ─────────────────────
def sumofsr_85(n):
    sum_val = 0
    for i in range(1, n + 1):
        sum_val = sum_val + 1 / i
    return sum_val

def code85():
    print(sumofsr_85(4))


# ── Code 86: Procedure sos (prints sum) ───────────────────────
def sos_86(n):
    sum_val = 0
    for i in range(1, n + 1):
        sum_val = sum_val + i
    print(sum_val)

def code86():
    sos_86(5)


# ── Code 87: Procedure sumofsr (prints sum) ───────────────────
def sumofsr_87(n):
    sum_val = 0
    for i in range(1, n + 1):
        sum_val = sum_val + 1 / i
    print(sum_val)

def code87():
    sumofsr_87(4)


# ── Code 88: Function Reverse Number ─────────────────────────
def Rev_88(n):
    b = 0
    while n > 0:
        a = n % 10
        n = n // 10
        b = b * 10 + a
    return b

def code88():
    print(Rev_88(1234))


# ── Code 89: Procedure Reverse Number (prints) ───────────────
def rev_89(n):
    b = 0
    while n > 0:
        a = n % 10
        n = n // 10
        b = b * 10 + a
    print(b)

def code89():
    rev_89(1234)


# ── Code 90: Function Palindrome Check ───────────────────────
def Palindrome_90(num):
    b = 0
    n = num
    while num > 0:
        a = num % 10
        b = b * 10 + a
        num = num // 10
    if b == n:
        return "Palindrome"
    else:
        return "Not Palindrome"

def code90():
    print(Palindrome_90(121))
    print(Palindrome_90(12132))


# ── Code 91: Procedure Palindrome Check (prints) ─────────────
def Palindrome_91(num):
    b = 0
    n = num
    while num > 0:
        a = num % 10
        b = b * 10 + a
        num = num // 10
    if b == n:
        print("Palindrome")
    else:
        print("Not Palindrome")

def code91():
    Palindrome_91(121)


# ── Code 92: Function funn (a=4, b=4, c=7) ───────────────────
def funn_92(a, b, c):
    for each in range(3, 6):
        a = (c + c) ^ b
        if (a + c) < (c + a):
            b = (a + 11) + c
        else:
            c = b + b
            a = 8 + b
            continue
    return a + b

def code92():
    print(funn_92(4, 4, 7))


# ── Code 93: Function funn (a=7, b=4, c=2) ───────────────────
def funn_93(a, b, c):
    c = a + a + b + b
    b = c + c + b + b
    a = b - a
    return a + b

def code93():
    print(funn_93(7, 4, 2))


# ── Code 94: Function funn (a=5, b=5, c=5) ───────────────────
def funn_94(a, b, c):
    if (c & a) < a and (a * b) < b:
        c = (a * 2) + b
    return a + b + c

def code94():
    print(funn_94(5, 5, 5))


# ============================================================
# Main — run all codes
# ============================================================
if __name__ == "__main__":
    import sys

    # Map code number to function
    codes = {
        1: code1, 2: code2, 3: code3, 4: code4, 5: code5,
        6: code6, 7: code7, 8: code8, 9: code9, 10: code10,
        11: code11, 12: code12, 13: code13, 14: code14, 15: code15,
        16: code16, 17: code17, 18: code18, 19: code19, 20: code20,
        21: code21, 22: code22, 23: code23, 24: code24, 25: code25,
        26: code26, 27: code27, 28: code28, 29: code29, 30: code30,
        31: code31, 32: code32, 33: code33, 34: code34, 35: code35,
        36: code36, 37: code37, 38: code38, 39: code39, 40: code40,
        41: code41, 42: code42, 43: code43, 44: code44, 45: code45,
        46: code46, 47: code47, 48: code48, 49: code49, 50: code50,
        51: code51, 52: code52, 53: code53, 54: code54, 55: code55,
        56: code56, 57: code57, 58: code58, 59: code59, 60: code60,
        61: code61, 62: code62, 63: code63, 64: code64, 65: code65,
        66: code66, 67: code67, 68: code68, 69: code69, 70: code70,
        71: code71, 72: code72, 73: code73, 74: code74, 75: code75,
        76: code76, 77: code77, 78: code78, 79: code79, 80: code80,
        81: code81, 82: code82, 83: code83, 84: code84, 85: code85,
        86: code86, 87: code87, 88: code88, 89: code89, 90: code90,
        91: code91, 92: code92, 93: code93, 94: code94,
    }

    if len(sys.argv) > 1:
        # Run a specific code: python pseudocode_solutions.py 5
        try:
            n = int(sys.argv[1])
            if n in codes:
                print(f"\n--- Code {n} ---")
                codes[n]()
            else:
                print(f"Code {n} not found. Valid range: 1-94")
        except ValueError:
            print("Usage: python pseudocode_solutions.py <code_number>")
    else:
        # Run non-interactive codes automatically
        non_interactive = [2, 3, 5, 17, 19, 21, 32, 33, 34, 36, 37, 38, 39,
                           42, 43, 44, 45, 47, 48, 51, 52, 53, 63, 64, 65,
                           66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77,
                           78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89,
                           90, 91, 92, 93, 94]
        for n in non_interactive:
            print(f"\n--- Code {n} ---")
            codes[n]()
