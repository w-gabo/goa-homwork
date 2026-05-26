
num = int(input("შეიყვანე რიცხვი: "))

if num % 2 == 0:
    print("ლუწი")
else:
    print("კენტი")


    num = int(input("შეიყვანე რიცხვი: "))

if num > 0:
    print("დადებითია")
else:
    print("უარყოფითია")


    age = int(input("შეიყვანე ასაკი: "))

if age >= 18:
    print("შეგიძლია ხმის მიცემა")
else:
    print("ჯერ პატარა ხარ")



score = int(input("შეიყვანე ქულა (0-100): "))

if score >= 50:
    print("ჩააბარე")
else:
    print("ვერ ჩააბარე") 
    
    
    
password = "1234"
user_input = input("შეიყვანე პაროლი: ")

if user_input == password:
    print("სწორია")
else:
    print("არასწორია")