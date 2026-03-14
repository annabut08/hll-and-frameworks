from datetime import datetime

year = int(input("Введіть рік вашого народження: "))
today = datetime.now().year
age = today - year
print(f"Ваш вік = {age}")
