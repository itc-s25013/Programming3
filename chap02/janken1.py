import random

win = 0
lose = 0 
draw = 0

Hand = ["グー", "チョキ", "パー"]

print("じゃんけんのルールを説明します。グーの場合はr、チョキの場合はs、パーの場合はp、終了する場合はqを押してください")

while True:

    print("勝ち：", win, "負け", lose, "あいこ", draw)

    user = input("最初はグー！じゃんけんぽん！！(r/s/p/q): ")

    if user == "q":
        print("じゃんけんを終了します。")
        break

    if user == "r":
        userHand = "グー"
    elif user == "s":
        userHand = "チョキ"
    elif user == "p":
        userHand = "パー"
    else:
        print("r、s、p、qいずれかを入力してください。")
        continue

    print("あなた：", userHand)

    cpuHand = random.choice(Hand)
    print("コンピュータ：", cpuHand)

    if userHand == cpuHand:
        print("あいこです")
        draw += 1
    elif userHand == "グー" and cpuHand == "チョキ":
        print("勝ちです")
        win += 1
    elif userHand == "チョキ" and cpuHand == "パー":
        print("勝ちです")
        win += 1
    elif userHand == "パー" and cpuHand == "グー":
        print("勝ちです")
        win += 1
    else:
        print("負けです")
        lose += 1
