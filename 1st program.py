#hotal bil

food = input("enter your meal type: ")
bill = int(input("enter your bill: "))

if food == "veg":
    print("you get 10% discount in your bill because your meal is 'veg' ")
    if bill >= 200:
        print("you have get more 10% discount in your bill because your bill is more then '200'")
elif food =="non veg":
        print("you get 50% discount because your meal is'non veg'")
        if bill >=500:
            print("and you get mor 10% discount  because your bil is more then '500'")
elif bill >=100:
     print("you get 10% discount")
else:
     print("no discount")