n = int(input("Masukkan Nilai n untuk batas deret Fibonanci : "))

a, b = 0,1

print("Deret Fibonanci hingga ", n, " : " )
while a <= n:
    print(a, end=" ")
    a, b = b, a + b