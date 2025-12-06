n=int(input('nhập n :'))
if 1000 <= n <= 9999:
    print('bạn đã nhập đúng')
    a = n // 1000
    b = (n // 100) % 10
    c = (n // 10) % 10
    d = n % 10
    tong = a + b + c + d
    print('Tổng các chữ số là:', tong)
else:
    print('số bạn nhập không phải là 4 số')
