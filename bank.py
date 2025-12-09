import numpy as np

n = int(input("چند حساب بانکی ایجاد میکنید؟ "))

names = []

balances = np.zeros(n)

for i in range(n):
    name = input(f"نام صاحب حساب {i+1}: ")
    balance = float(input(f"موجودی اولیه حساب {i+1}: "))

    names.append(name)
    balances[i] = balance

while True:
    print("\n===== منوی عملیات بانکی =====")
    print("1. نمایش موجودی همه حساب‌ها")
    print("2. سپرده‌گذاری در حساب")
    print("3. برداشت از حساب")
    print("4. نمایش حساب‌هایی با موجودی بیشتر از میانگین")
    print("5. خروج از برنامه")

    choice = input("گزینه مورد نظر را انتخاب کنید: ")


    if choice == "1":
        print("\n--- موجودی حساب‌ها ---")
        for i in range(n):
            print(f"{names[i]} : {balances[i]} تومان")


    elif choice == "2":
        user = input("نام صاحب حساب: ")
        if user in names:
            idx = names.index(user)
            amount = float(input("مبلغ سپرده: "))
            balances[idx] += amount
            print("سپرده‌گذاری انجام شد.")
        else:
            print("حسابی با این نام پیدا نشد!")

  
    elif choice == "3":
        user = input("نام صاحب حساب: ")
        if user in names:
            idx = names.index(user)
            amount = float(input("مبلغ برداشت: "))
            if balances[idx] >= amount:
                balances[idx] -= amount
                print("برداشت انجام شد.")
            else:
                print("موجودی کافی نیست!")
        else:
            print("حسابی با این نام پیدا نشد!")


    elif choice == "4":
        avg = np.mean(balances)
        print(f"\nمیانگین موجودی حساب‌ها: {avg}")
        print("حساب‌های با موجودی بیشتر از میانگین:")
        for i in range(n):
            if balances[i] > avg:
                print(f"{names[i]} : {balances[i]} تومان")


    elif choice == "5":
        print("خروج از برنامه...")
        break

    else:
        print("گزینه نامعتبر است!")
