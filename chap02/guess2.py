import random

score = 5
loop = 10
streak = 0

while loop > 0:
    for i in range(loop):
        num = random.randint(1, 10)
        ans = int(input("1~10までの数を入力してください："))

        if ans == 0:
            print("数当てを終了します")
            loop = 0
            break

        if num == ans:
            print("正解です")
            score += 10
            loop -= 1
            streak += 1
        else:
            print("不正解です")
            score -= 1
            streak = 0

    if streak == 10:
        print("パーフェクト達成")
        score += 100
        break

print("あなたのスコアは" + str(score) + "点です")
