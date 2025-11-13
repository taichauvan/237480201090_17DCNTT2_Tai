a=int(input('nhap vao so nguyen duong a :'))
b=int(input('nhap vao so nguyen duong b :'))
c=int(input('nhap vao so nguyen duong c :'))
if(a+b>c) and (a+c>b) and (b+c>a):
    print("ba gia tri vua nhap la 1 tam giac ")
else:
    print ('ba gia tri vua nhap khong la 1 tam giac ')