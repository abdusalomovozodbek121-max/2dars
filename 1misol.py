secund = int(input(" secundni yozing : "))

soat = secund // 3600
daqiqa = (secund %3600)// 60
sekund = secund % 60 

print("natija ", soat , ":", end=" ")
print(daqiqa ,":", end=" ")
print(sekund)