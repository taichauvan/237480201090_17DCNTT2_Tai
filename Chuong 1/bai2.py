t = int(input("Nhập vào số giây t: "))

gio = t // 3600
phut = (t % 3600) // 60
giay = t % 60              

print(f"{gio}:{phut}:{giay}")
