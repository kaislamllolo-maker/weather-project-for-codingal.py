temp = int(input("Enter temperature: "))

if temp < 10:
    wind = int(input("Enter wind speed: "))
    if wind > 20:
        print("Wear a coat and scarf")
    else:
        print("Wear a coat")

elif temp >= 10 and temp <= 20:
    rain = input("Is it raining (yes/no): ")
    if rain == "yes":
        print("Wear a jacket and carry umbrella")
    else:
        sun = input("Is it sunny (yes/no): ")
        if sun == "yes":
            print("Wear light clothes and sunglasses")
        else:
            print("Wear casual clothes")

else:
    print("Wear light summer clothes")
