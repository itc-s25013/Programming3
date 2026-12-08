def aisatu(namae, jikan):
    if jikan == 1:
        print(f"{namae}さん、おはよう!")
    elif jikan == 2:
        print(f"{namae}さん、こんにちは！")
    elif jikan == 3:
        print(f"{namae}さん、こんばんは!")
    elif jikan == 4:
        print(f"{namae}さん、おやすみなさい")
    else:
        print("1〜4の数字を入力してください。")

name = input("名前を教えてください: ")
timing = int(input("今の時間帯を数字で教えてください（1:朝, 2:昼, 3:夜, 4:寝る前）: "))

aisatu(name, timing)

