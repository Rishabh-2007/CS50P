
while True:
    try:
        a = input("Fraction: ")
        x,y = a.split("/")
        if(int(x) >= 0 and int(y) != 0):
            per = round((int(x)/int(y))*100)
            if(per == 0 or (per > 0 and per < 10)):
                print("E")
                break
            elif(per == 100 or (per > 90 and per < 100)):
                print("F")
                break
            elif(per < 100):
                print(f"{per}%")
                break
    except ValueError:
        pass
    except ZeroDivisionError:
        pass

