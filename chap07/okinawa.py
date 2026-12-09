okinawa={"県花":"デイゴ","県鳥":"ノグチゲラ",
             "県魚":"タカサゴ","県のお菓子":"ちんすこう" }

keylist = okinawa.keys()
print(keylist)

search = input("沖縄の何を調べますか？")

if search in keylist:
    print(f"沖縄の{search}は{okinawa[search]}です")

else:
    print("そのデータはありません")

