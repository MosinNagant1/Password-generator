import random
import string





while True:
    print(f"Нажмите Enter для генерации пароля")

    available = list("0123456789")
    set = input("Также вы можете указать желаемую длинну пароля: ")
    clear = ''.join(c for c in set if c in available)



    if clear != set:

            print("Используйте только цифры или числа, доступны 0123456789")



    else:
        try:
            if set.strip() == "":
                    lenght = 20
            else:
                    lenght = int(set)

                # Доступные символы
            symbols = string.ascii_letters + string.digits + string.punctuation

            password = ''.join(random.choice(symbols) for _ in range(lenght))
            print(f"{password}")

        except:
            pass
