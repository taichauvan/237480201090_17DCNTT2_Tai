while True:
    n = int(input('nhập n :'))
    if n >= 0:
        print('nhập đúng')
        if n%7 ==0 and n%5 ==0:
            print("n chia hết cho 5 và 7")
        else:
            print('n không chia hết cho 5 và 7 ')
        break
    else:
        print("Nhập sai")


