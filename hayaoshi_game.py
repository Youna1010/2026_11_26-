import tkinter as tk
import random

score = 0
high_score = 0
time_left = 30
timer_id = None

root = tk.Tk()
root.title("30秒早押しチャレンジ")
root.geometry("550x450")
frame_opening = tk.Frame(root, bg="white")
frame_game = tk.Frame(root, bg="white")
frame_result = tk.Frame(root, bg="white")

for frame in (frame_opening, frame_game, frame_result):
    frame.place(relwidth=1, relheight=1)
def show_opening():
    if timer_id is not None:
        root.after_cancel(timer_id)
    label_top_high.config(text=f"現在のハイスコア: {high_score} 点")
    frame_opening.tkraise()

def start_game():
    global score, time_left
    score = 0
    time_left = 30
    label_score.config(text=f"スコア: {score}")
    label_timer.config(text=f"残り時間: {time_left} 秒", fg="black")
    btn_target.place(x=200, y=200)
    frame_game.tkraise()
    countdown()

def countdown():
    global time_left, timer_id
    if time_left > 0:
        label_timer.config(text=f"残り時間: {time_left} 秒")
        if time_left <= 5:
            label_timer.config(fg="red")
        time_left -= 1
        timer_id = root.after(1000, countdown)
    else:
        show_result()

def click_target():
    global score
    if time_left > 0:
        score += 10
        label_score.config(text=f"スコア: {score}")
        new_x = random.randint(40, 380)
        new_y = random.randint(120, 330)
        btn_target.place(x=new_x, y=new_y)

def show_result():
    global timer_id, high_score
    if timer_id is not None:
        root.after_cancel(timer_id)
        timer_id = None
    if score > high_score:
        high_score = score
        rank_msg = "🎉 NEW RECORD! ハイスコア更新！"
    elif score >= 300:
        rank_msg = "評価: Sランク（神速の指さばき！）"
    elif score >= 200:
        rank_msg = "評価: Aランク（かなり速い！）"
    else:
        rank_msg = "評価: Bランク（次はもっと狙おう！）"

    label_final_score.config(text=f"最終スコア: {score} 点")
    label_rank.config(text=rank_msg)
    frame_result.tkraise()

tk.Label(frame_opening, text="30秒 ランダム早押しゲーム", bg="white", font=("Meiryo", 18, "bold")).pack(pady=50)
label_top_high = tk.Label(frame_opening, text="現在のハイスコア: 0 点", bg="white", fg="#FF6600", font=("Meiryo", 13, "bold"))
label_top_high.pack(pady=10)

tk.Button(
    frame_opening,
    text="スタート",
    bg="#4DA6FF",
    fg="white",
    font=("Meiryo", 13, "bold"),
    width=20,
    height=3,
    command=start_game
).pack(pady=30)

label_timer = tk.Label(frame_game, text="残り時間: 30 秒", bg="white", font=("Meiryo", 14, "bold"))
label_timer.pack(pady=10)

label_score = tk.Label(frame_game, text="スコア: 0", bg="white", font=("Meiryo", 16, "bold"))
label_score.pack(pady=5)
btn_target = tk.Button(
    frame_game,
    text="ここをクリック！",
    bg="#FF5555",
    fg="white",
    font=("Meiryo", 11, "bold"),
    width=15,
    height=2,
    command=click_target
)
btn_target.place(x=200, y=200)

tk.Button(
    frame_game,
    text="終了して結果へ",
    bg="#FFCC00",
    fg="black",
    font=("Meiryo", 10),
    width=16,
    height=1,
    command=show_result
).pack(side="bottom", pady=15)

tk.Label(frame_result, text="タイムアップ！結果発表", bg="white", fg="red", font=("Meiryo", 18, "bold")).pack(pady=35)
label_final_score = tk.Label(frame_result, text="最終スコア: 0 点", bg="white", font=("Meiryo", 18, "bold"))
label_final_score.pack(pady=10)
label_rank = tk.Label(frame_result, text="", bg="white", fg="#0066CC", font=("Meiryo", 13, "bold"))
label_rank.pack(pady=10)

tk.Button(
    frame_result,
    text="トップに戻る",
    bg="#00FF00",
    fg="black",
    font=("Meiryo", 12, "bold"),
    width=20,
    height=3,
    command=show_opening
).pack(pady=25)


show_opening()
root.mainloop()