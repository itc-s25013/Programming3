import random

num = random.randint(1, 20)
count = 0

for i in range(6):
    ans = int(input("1~20までの数を入力してください。"))
    count += 1

    if ans < num:
        print("あなたの想定値は小さいです。")
    elif ans > num:
        print("あなたの想定値は大きいです。")
    else:
        print("当たり！ " + str(count) + "回で当てました！")
        break
else:
    print("残念！正解は" + str(num) + "でした！")
        
