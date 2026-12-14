summa = int(input("summani kiriting : "))

f1= summa // 50000
f2 = (summa % 50000) // 10000
f3 = (summa % 50000) %10000 //1000
print("50 talik ",f1,"ta")
print("10 talik ",f2,"ta")
print("1 talik ",f3,"ta")