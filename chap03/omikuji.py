import random

def omikuji(kuji):
    if kuji == 1:
        unsei = random.randint(1, 10)

        if unsei == 1:
            kekka = "大吉"
        elif unsei == 2 or unsei == 3:
            kekka = "中吉"
        elif 4 <= unsei <= 7:
            kekka = "小吉"
        elif unsei == 8 or unsei == 9:
            kekka = "吉"
        else:
            kekka = "凶"

        print(f"あなたの運勢は「{kekka}」です。")
        
    elif kuji == 2:
        print("おみくじは引きません。")
    else:
        print("1か2を入力してください。")






kuji = int(input("おみくじを引きますか？1=はい 2=いいえ"))


omikuji(kuji)
