import tkinter as tk
import random
import os
from PIL import Image, ImageTk

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMG_DIR = os.path.join(BASE_DIR, "画像")

MENU_ITEMS = [
    {"id": "coffee", "name": "コーヒー", "emoji": "☕", "file": "coffee.png"},
    {"id": "latte", "name": "抹茶ラテ", "emoji": "🍵", "file": "latte.png"},
    {"id": "cake", "name": "ケーキ", "emoji": "🍰", "file": "cake.png"},
    {"id": "parfait", "name": "パフェ", "emoji": "🍨", "file": "parfait.png"},
    {"id": "bread", "name": "クロワッサン", "emoji": "🥐", "file": "bread.png"},
    {"id": "sandwich", "name": "サンドイッチ", "emoji": "🥪", "file": "sandwich.png"},
    {"id": "toast", "name": "ピザトースト", "emoji": "🍕", "file": "toast.png"},
    {"id": "hotdog", "name": "ホットドッグ", "emoji": "🌭", "file": "hotdog.png"},
    {"id": "burger", "name": "ハンバーガー", "emoji": "🍔", "file": "burger.png"},
    {"id": "omelet", "name": "オムライス", "emoji": "🍳", "file": "omelet.png"},
    {"id": "napolitan", "name": "ナポリタン", "emoji": "🍝", "file": "napolitan.png"},
    {"id": "gratin", "name": "グラタン", "emoji": "🥘", "file": "gratin.png"},
    {"id": "hamburg", "name": "ハンバーグ", "emoji": "🍽️", "file": "hamburger_steak.png"},
]

score = 0
combo = 0
max_combo = 0
time_left = 120
is_playing = False
current_order = []
player_tray = []
loaded_images_tray = {}
loaded_images_btn = {}

root = tk.Tk()
root.title("カフェの注文さばきゲーム（フルメニュー版）")
root.geometry("680x670")

frame_title = tk.Frame(root, bg="#FFF8E7")
frame_play = tk.Frame(root, bg="#FFF8E7")
frame_result = tk.Frame(root, bg="#FFF8E7")

for f in (frame_title, frame_play, frame_result):
    f.place(relwidth=1, relheight=1)

def load_game_images():
    global loaded_images_tray, loaded_images_btn
    for item in MENU_ITEMS:
        path1 = os.path.join(IMG_DIR, item["file"])
        path2 = os.path.join(BASE_DIR, item["file"])
        target_path = path1 if os.path.exists(path1) else (path2 if os.path.exists(path2) else None)

        if target_path:
            try:
                img = Image.open(target_path)
                img_tray = img.resize((70, 70), Image.Resampling.LANCZOS)
                img_btn = img.resize((64, 64), Image.Resampling.LANCZOS)
                loaded_images_tray[item["id"]] = ImageTk.PhotoImage(img_tray)
                loaded_images_btn[item["id"]] = ImageTk.PhotoImage(img_btn)
            except Exception as e:
                print(f"読み込みエラー ({item['file']}): {e}")
                loaded_images_tray[item["id"]] = None
                loaded_images_btn[item["id"]] = None
        else:
            print(f"見つかりません: {item['file']}")
            loaded_images_tray[item["id"]] = None
            loaded_images_btn[item["id"]] = None

load_game_images()

def start_game():
    global score, combo, max_combo, time_left, is_playing
    score = 0
    combo = 0
    max_combo = 0
    time_left = 120
    is_playing = True

    update_status()
    label_feedback.config(text="注文と同じ順番でボタンを押して提供しよう！", fg="#5D4037")
    next_order()
    frame_play.tkraise()
    countdown()

def next_order():
    global current_order, player_tray
    player_tray = []
    count = 2 if score < 1000 else (3 if score < 2500 else 4)
    current_order = [random.choice(MENU_ITEMS) for _ in range(count)]
    update_trays()

def update_trays():
    for widget in frame_order_images.winfo_children():
        widget.destroy()

    for item in current_order:
        img = loaded_images_tray.get(item["id"])
        if img:
            tk.Label(frame_order_images, image=img, bg="white", relief="solid", bd=1).pack(side="left", padx=4)
        else:
            tk.Label(frame_order_images, text=item["emoji"], font=("Meiryo", 22), bg="white", relief="solid", bd=1, width=3).pack(side="left", padx=4)

    for widget in frame_tray_images.winfo_children():
        widget.destroy()

    if not player_tray:
        tk.Label(frame_tray_images, text="（ボタンを押して乗せる）", bg="#FFFDE7", fg="#795548", font=("Meiryo", 11)).pack(pady=24)
    else:
        for item in player_tray:
            img = loaded_images_tray.get(item["id"])
            if img:
                tk.Label(frame_tray_images, image=img, bg="#FFFDE7", relief="ridge", bd=1).pack(side="left", padx=4)
            else:
                tk.Label(frame_tray_images, text=item["emoji"], font=("Meiryo", 18), bg="#FFFDE7", relief="ridge", bd=1, width=3).pack(side="left", padx=4)

def update_status():
    label_status.config(text=f"残り時間: {time_left}秒 ｜ スコア: {score}点 ｜ {combo}コンボ")

def press_menu(item):
    global score, combo, max_combo
    if not is_playing:
        return

    step = len(player_tray)
    if item["id"] == current_order[step]["id"]:
        player_tray.append(item)
        update_trays()

        if len(player_tray) == len(current_order):
            combo += 1
            if combo > max_combo:
                max_combo = combo
            bonus = combo * 25
            gained = 100 + bonus
            score += gained
            label_feedback.config(text=f"提供完了！ +{gained}点（{combo}コンボボーナス！）", fg="#2E7D32")
            update_status()
            next_order()
    else:
        combo = 0
        player_tray.clear()
        update_trays()
        update_status()
        label_feedback.config(text="オーダーミス！最初から乗せ直そう！", fg="#C62828")

def countdown():
    global time_left, is_playing
    if not is_playing:
        return
    if time_left > 0:
        time_left -= 1
        update_status()
        root.after(1000, countdown)
    else:
        is_playing = False
        show_result()

def show_result():
    if score >= 6000:
        rank = "Sランク（伝説のカリスマカフェオーナー！）"
    elif score >= 3500:
        rank = "Aランク（大繁盛店のエース店員！）"
    elif score >= 1800:
        rank = "Bランク（一人前のカフェ店員！）"
    else:
        rank = "Cランク（見習い店員！次はコンボを狙おう）"

    label_final.config(text=f"最終スコア：{score} 点\n最大コンボ：{max_combo} コンボ\n\n{rank}")
    frame_result.tkraise()

tk.Label(frame_title, text="☕ カフェの注文さばきゲーム 🍔", bg="#FFF8E7", fg="#4E342E", font=("Meiryo", 22, "bold")).pack(pady=100)
tk.Label(frame_title, text="全13種類のスイーツ＆軽食メニューをさばききろう！\n制限時間は2分（120秒）！連続成功でコンボボーナス！", bg="#FFF8E7", fg="#6D4C41", font=("Meiryo", 11)).pack(pady=10)
tk.Button(frame_title, text="開店する（スタート）", bg="#6D4C41", fg="white", font=("Meiryo", 14, "bold"), width=20, height=2, command=start_game).pack(pady=40)

label_status = tk.Label(frame_play, text="", bg="#EFEBE9", fg="#3E2723", font=("Meiryo", 11, "bold"), width=62, pady=6)
label_status.pack(pady=8)

tk.Label(frame_play, text="▼ お客さんの注文（左から順番に！）", bg="#FFF8E7", fg="#5D4037", font=("Meiryo", 10, "bold")).pack()
frame_order_images = tk.Frame(frame_play, bg="white", relief="solid", bd=2, padx=8, pady=6)
frame_order_images.pack(pady=3)

tk.Label(frame_play, text="▼ あなたのトレイ", bg="#FFF8E7", fg="#5D4037", font=("Meiryo", 10, "bold")).pack(pady=(4, 0))
frame_tray_images = tk.Frame(frame_play, bg="#FFFDE7", relief="ridge", bd=2, width=360, height=88)
frame_tray_images.pack(pady=3)
frame_tray_images.pack_propagate(False)

label_feedback = tk.Label(frame_play, text="", bg="#FFF8E7", font=("Meiryo", 10, "bold"))
label_feedback.pack(pady=3)

btn_area = tk.Frame(frame_play, bg="#FFF8E7")
btn_area.pack(pady=4)
for idx, item in enumerate(MENU_ITEMS):
    r, c = divmod(idx, 5)
    img = loaded_images_btn.get(item["id"])

    if img:
        btn = tk.Button(
            btn_area, text=item["name"], image=img, compound="top",
            bg="#D7CCC8", fg="#3E2723", font=("Meiryo", 8, "bold"),
            width=105, height=88,
            command=lambda it=item: press_menu(it)
        )
    else:
        btn = tk.Button(
            btn_area, text=f"{item['emoji']}\n{item['name']}",
            bg="#D7CCC8", fg="#3E2723", font=("Meiryo", 9, "bold"),
            width=12, height=4,
            command=lambda it=item: press_menu(it)
        )
    btn.grid(row=r, column=c, padx=5, pady=4)

tk.Label(frame_result, text="⏰ 閉店タイムアップ！", bg="#FFF8E7", fg="#4E342E", font=("Meiryo", 22, "bold")).pack(pady=90)
label_final = tk.Label(frame_result, text="", bg="#FFF8E7", fg="#BF360C", font=("Meiryo", 13, "bold"))
label_final.pack(pady=20)
tk.Button(frame_result, text="タイトルへ戻る", bg="#8D6E63", fg="white", font=("Meiryo", 12, "bold"), width=20, height=2, command=frame_title.tkraise).pack(pady=30)

frame_title.tkraise()
root.mainloop()