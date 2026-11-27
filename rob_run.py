
import tkinter as tk
import random
import math

BG = "#080808"
PANEL = "#151015"
RED = "#ff304f"
GOLD = "#ffd166"

root = tk.Tk()
root.title("ROB RUN COMPANION")
root.geometry("1100x720")
root.configure(bg=BG)

entities = []
loot_count = 0
show_esp = True
show_skeletons = True
show_radar = True
aim_sandbox = True

header = tk.Frame(root, bg="#19080d", height=65)
header.pack(fill="x")

tk.Label(
    header, text="ROB RUN // COMPANION",
    bg="#19080d", fg=RED,
    font=("Consolas", 21, "bold")
).pack(side="left", padx=20, pady=15)

tk.Label(
    header, text="OFFLINE SIMULATION",
    bg="#19080d", fg="#70ff9b",
    font=("Consolas", 10)
).pack(side="right", padx=20)

main = tk.Frame(root, bg=BG)
main.pack(fill="both", expand=True, padx=12, pady=12)

sidebar = tk.Frame(main, bg=PANEL, width=205)
sidebar.pack(side="left", fill="y", padx=(0, 12))
sidebar.pack_propagate(False)

world = tk.Canvas(
    main, bg="#0d0d0d",
    highlightthickness=1,
    highlightbackground="#8d2032"
)
world.pack(side="left", fill="both", expand=True)

def create_entities():
    global entities
    entities = []

    for i in range(8):
        entities.append({
            "type": "PLAYER",
            "name": f"BOT_{i+1}",
            "x": random.uniform(.1, .9),
            "y": random.uniform(.1, .9),
            "dx": random.uniform(-.002, .002),
            "dy": random.uniform(-.002, .002)
        })

    for i in range(15):
        entities.append({
            "type": "LOOT",
            "name": f"LOOT_{i+1}",
            "x": random.uniform(.1, .9),
            "y": random.uniform(.1, .9),
            "collected": False
        })

def add_button(label, command):
    tk.Button(
        sidebar, text=label, command=command,
        bg="#301019", fg="white",
        activebackground=RED,
        relief="flat", font=("Consolas", 10, "bold"),
        pady=10
    ).pack(fill="x", padx=10, pady=5)

def toggle(name):
    global show_esp, show_skeletons, show_radar, aim_sandbox

    if name == "esp":
        show_esp = not show_esp
    elif name == "skeleton":
        show_skeletons = not show_skeletons
    elif name == "radar":
        show_radar = not show_radar
    elif name == "aim":
        aim_sandbox = not aim_sandbox

def collect_loot():
    global loot_count

    for item in entities:
        if item["type"] == "LOOT" and not item["collected"]:
            if math.dist((item["x"], item["y"]), (.5, .5)) < .18:
                item["collected"] = True
                loot_count += 1

    loot_label.config(text=f"Collected: {loot_count}")

def reset():
    global loot_count
    loot_count = 0
    loot_label.config(text="Collected: 0")
    create_entities()

def draw_skeleton(x, y):
    bones = [
        (x, y-25, x, y-8),
        (x, y-8, x-12, y+5),
        (x, y-8, x+12, y+5),
        (x, y-8, x, y+15),
        (x, y+15, x-10, y+30),
        (x, y+15, x+10, y+30)
    ]

    world.create_oval(
        x-5, y-35, x+5, y-25,
        outline=RED, width=2
    )

    for x1, y1, x2, y2 in bones:
        world.create_line(x1, y1, x2, y2, fill=RED, width=2)

def render():
    world.delete("all")

    w = world.winfo_width()
    h = world.winfo_height()

    if w < 50 or h < 50:
        root.after(100, render)
        return

    for i in range(1, 10):
        world.create_line(w*i/10, 0, w*i/10, h, fill="#20151a")
        world.create_line(0, h*i/10, w, h*i/10, fill="#20151a")

    cx, cy = w/2, h/2

    world.create_oval(
        cx-5, cy-5, cx+5, cy+5,
        fill="#55ff88", outline=""
    )

    if show_radar:
        world.create_oval(
            15, 15, 155, 155,
            outline=RED, width=2
        )

    players = [e for e in entities if e["type"] == "PLAYER"]

    for e in entities:
        x, y = e["x"]*w, e["y"]*h

        if e["type"] == "PLAYER":
            if show_esp:
                world.create_rectangle(
                    x-15, y-25, x+15, y+30,
                    outline=RED, width=2
                )
                world.create_text(
                    x, y-40, text=e["name"],
                    fill=RED, font=("Consolas", 9)
                )

            if show_skeletons:
                draw_skeleton(x, y)

            if show_radar:
                rx = 85 + (e["x"]-.5)*130
                ry = 85 + (e["y"]-.5)*130
                world.create_oval(
                    rx-3, ry-3, rx+3, ry+3,
                    fill=RED, outline=""
                )

        elif not e["collected"]:
            if show_esp:
                world.create_rectangle(
                    x-5, y-5, x+5, y+5,
                    fill=GOLD, outline=""
                )
                world.create_text(
                    x+25, y, text="LOOT",
                    fill=GOLD, font=("Consolas", 8)
                )

            if show_radar:
                rx = 85 + (e["x"]-.5)*130
                ry = 85 + (e["y"]-.5)*130
                world.create_oval(
                    rx-2, ry-2, rx+2, ry+2,
                    fill=GOLD, outline=""
                )

    if aim_sandbox and players:
        target = min(
            players,
            key=lambda e: math.dist(
                (e["x"], e["y"]), (.5, .5)
            )
        )

        tx, ty = target["x"]*w, target["y"]*h

        world.create_oval(
            tx-10, ty-10, tx+10, ty+10,
            outline="#55ff88", width=2
        )

        target_label.config(text=f"Sandbox target: {target['name']}")
    else:
        target_label.config(text="Aim sandbox: OFF")

    root.after(33, render)

def update():
    for e in entities:
        if e["type"] == "PLAYER":
            e["x"] += e["dx"]
            e["y"] += e["dy"]

            if not .05 < e["x"] < .95:
                e["dx"] *= -1
            if not .05 < e["y"] < .95:
                e["dy"] *= -1

    root.after(33, update)

tk.Label(
    sidebar, text="VISUAL MODULES",
    bg=PANEL, fg=RED,
    font=("Consolas", 13, "bold")
).pack(pady=15)

add_button("TOGGLE ESP", lambda: toggle("esp"))
add_button("TOGGLE SKELETONS", lambda: toggle("skeleton"))
add_button("TOGGLE RADAR", lambda: toggle("radar"))
add_button("AIM SANDBOX", lambda: toggle("aim"))
add_button("SIMULATE LOOT", collect_loot)
add_button("RESET WORLD", reset)

loot_label = tk.Label(
    sidebar, text="Collected: 0",
    bg=PANEL, fg=GOLD,
    font=("Consolas", 11)
)
loot_label.pack(pady=20)

target_label = tk.Label(
    sidebar, text="No target",
    bg=PANEL, fg=RED,
    font=("Consolas", 9)
)
target_label.pack(pady=10)

tk.Label(
    sidebar, text="CART3R // VERSION 1.0",
    bg=PANEL, fg="#777777"
).pack(side="bottom", pady=15)

create_entities()
root.after(100, render)
root.after(100, update)
root.mainloop()
