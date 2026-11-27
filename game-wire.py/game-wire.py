
import tkinter as tk
def draw():
    canvas.delete("all")

    if proc == 0:
        canvas.create_text(
            250, 100,
            text="ゲームスタート"
        )

        canvas.create_rectangle(
            170, 200, 330, 260,
            fill="#00ccff"
        )

        canvas.create_text(
            250, 230,
            text="スタート"
        )

    elif proc == 1:
        canvas.create_text(
            250, 100,
            text="ゲームプレイ中"
        )

        canvas.create_rectangle(
            170, 200, 330, 260,
            fill="#ffcc00"
        )

        canvas.create_text(
            250, 230,
            text="終了"
        )

    elif proc == 2:
        canvas.create_text(
            250, 100,
            text="ゲームクリア",
            fill="#ff0000"
        )

        canvas.create_rectangle(
            170, 200, 330, 260,
            fill="#00ff00"
        )

        canvas.create_text(
            250, 230,
            text="もう一回プレイする"
        )

def click(e):
    global proc
    if proc == 0:
        proc = 1

    elif proc == 1:
        proc = 2

    elif proc == 2:
        proc = 0
    draw()

def main():
    canvas.bind("<Button>", click)
    draw()
    root.mainloop()

root = tk.Tk()
root.title("ゲーム進行管理")
canvas = tk.Canvas(
    root,
    width=500,
    height=400,
    bg="white"
)
canvas.pack()
proc = 0
main()
