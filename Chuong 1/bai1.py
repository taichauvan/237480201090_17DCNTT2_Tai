r=int(input('nhập vào bán kính r :'))
pi=3.14
if r<=0:
    print('nhập r > 0')
else:
    chu_vi = 2 * pi * r
    dien_tich = pi * r * r
    print('Chu vi là:', chu_vi)
    print('Diện tích là:', dien_tich)
