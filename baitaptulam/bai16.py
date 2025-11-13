while True:
    n = int(input("nhập các số chẵn :"))

    if n >= 10:
        print("nhập đúng ")
        break
    else:
        if n % 3 == 0 and 0 <= n <= 50:
            print("chia hết và nhỏ hơn")
        else:
            print("không chia hết hoặc lớn hơn 50")
