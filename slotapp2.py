import tkinter as tk
import random


# コインの初期枚数
coins = 100

# 各リールが回転中かどうか
spinning = [False, False, False]

# 表示する数字
numbers = [1, 1, 1]


# リールを回転させる関数
def spin(index):

    if spinning[index]:

        # 1～9のランダムな数字
        numbers[index] = random.randint(1, 9)

        # 画面の数字を更新
        labels[index]["text"] = numbers[index]

        # 50ミリ秒後にもう一度spinを実行
        root.after(50, spin, index)


# スタートボタン
def start():

    global coins

    # 回転中なら新しいプレイを開始しない
    if any(spinning):
        return

    # コインが0枚ならプレイできない
    if coins <= 0:
        result_label["text"] = "コイン切れ！ゲーム終了"
        return

    # 1プレイにつき1枚消費
    coins -= 1
    coin_label["text"] = f"コイン：{coins}枚"

    # 結果表示を消す
    result_label["text"] = ""

    # 3つのリールを回転状態にする
    for i in range(3):
        spinning[i] = True
        spin(i)


# ストップボタン
def stop(index):

    # 回転中のリールだけ停止
    if not spinning[index]:
        return

    spinning[index] = False

    # 3つすべて停止しているか確認
    if spinning == [False, False, False]:
        check_result()


# 結果判定
def check_result():

    global coins

    # 777なら大当たり
    if numbers == [7, 7, 7]:

        # 100枚獲得
        coins += 100
        result_label["text"] = "🎉 大当たり！ +100枚 🎉"

    else:
        result_label["text"] = "ハズレ"

    # コイン表示を更新
    coin_label["text"] = f"コイン：{coins}枚"

    # コインがなくなったら終了
    if coins == 0:
        result_label["text"] += "\nコイン切れ！ゲーム終了"


# メイン画面作成
root = tk.Tk()

root.title("シンプルスロット")
root.geometry("500x350")


# コイン表示
coin_label = tk.Label(
    root,
    text=f"コイン：{coins}枚",
    font=("Arial", 18)
)

coin_label.grid(
    row=0,
    column=0,
    columnspan=3,
    pady=10
)


# 数字表示用ラベル
labels = []

for i in range(3):

    label = tk.Label(
        root,
        text="1",
        font=("Arial", 50),
        width=3,
        relief="solid"
    )

    label.grid(row=1, column=i, padx=10, pady=20)

    labels.append(label)


# ストップボタン3つ
for i in range(3):

    button = tk.Button(
        root,
        text="STOP",
        font=("Arial", 15),
        command=lambda i=i: stop(i)
    )

    button.grid(row=2, column=i, padx=10)


# スタートボタン
start_button = tk.Button(
    root,
    text="START",
    font=("Arial", 18),
    command=start
)

start_button.grid(
    row=3,
    column=0,
    columnspan=3,
    pady=20
)


# 結果表示
result_label = tk.Label(
    root,
    text="",
    font=("Arial", 20)
)

result_label.grid(
    row=4,
    column=0,
    columnspan=3
)


# 画面表示
root.mainloop()
