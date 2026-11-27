import tkinter as tk

score = 0
root = tk.Tk()
root.title("画面遷移ゲーム")
root.geometry("500x400")
frame_opening = tk.Frame(root, bg="white")
frame_game = tk.Frame(root, bg="white")
frame_result = tk.Frame(root, bg="white")

for frame in (frame_opening, frame_game, frame_result):
    frame.place(relwidth=1, relheight=1)

def show_opening():
    frame_opening.tkraise()

def start_game():
    global score
    score = 0
    label_score.config(text=f"スコア: {score}")
    frame_game.tkraise()

def add_score():
    global score
    score += 10
    label_score.config(text=f"スコア: {score}")

def show_result():
    label_final_score.config(text=f"最終スコア: {score}")
    frame_result.tkraise()

tk.Label(frame_opening, text="ゲームスタート", bg="white", font=("Meiryo", 16)).pack(pady=60)
tk.Button(
    frame_opening,
    text="スタート",
    bg="#4DA6FF",
    fg="white",
    font=("Meiryo", 12, "bold"),
    width=20,
    height=3,
    command=start_game
).pack()
tk.Label(frame_game, text="ゲームプレイ中", bg="white", font=("Meiryo", 14)).pack(pady=25)
label_score = tk.Label(frame_game, text="スコア: 0", bg="white", font=("Meiryo", 16, "bold"))
label_score.pack(pady=10)

tk.Button(
    frame_game,
    text="スコア +10",
    bg="#80D4FF",
    fg="black",
    font=("Meiryo", 11),
    width=20,
    height=2,
    command=add_score
).pack(pady=10)

tk.Button(
    frame_game,
    text="終了して結果へ",
    bg="#FFCC00",
    fg="black",
    font=("Meiryo", 11),
    width=20,
    height=3,
    command=show_result
).pack(pady=10)

tk.Label(frame_result, text="結果発表", bg="white", fg="red", font=("Meiryo", 16, "bold")).pack(pady=35)
label_final_score = tk.Label(frame_result, text="最終スコア: 0", bg="white", font=("Meiryo", 16))
label_final_score.pack(pady=10)

tk.Button(
    frame_result,
    text="トップに戻る",
    bg="#00FF00",
    fg="black",
    font=("Meiryo", 11),
    width=20,
    height=3,
    command=show_opening
).pack(pady=20)

show_opening()
root.mainloop()