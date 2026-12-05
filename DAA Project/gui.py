import time
import tkinter as tk
from tkinter import filedialog

from algorithms import closest_pair, brute_force, karatsuba
from benchmark import read_file

CANVAS_W, CANVAS_H = 600, 500
COORD_MAX = 10000


class App:
    def __init__(self, root):
        self.root = root
        root.title("Divide and Conquer Visualiser")

        self.steps = []        
        self.index = 0         
        self.kind = None
        self.data = None
        self.playing = False

        
        top = tk.Frame(root, padx=8, pady=8)
        top.pack(fill="x")
        tk.Button(top, text="Open File...", command=self.open_file, width=12).pack(side="left")
        self.btn_run = tk.Button(top, text="Run (instant)", command=self.run_all, width=12)
        self.btn_run.pack(side="left", padx=4)
        self.btn_step = tk.Button(top, text="Next Step", command=self.next_step, width=12)
        self.btn_step.pack(side="left", padx=4)
        self.btn_play = tk.Button(top, text="Play", command=self.toggle_play, width=12)
        self.btn_play.pack(side="left", padx=4)
        self.btn_reset = tk.Button(top, text="Reset", command=self.reset, width=12)
        self.btn_reset.pack(side="left", padx=4)
        self.file_label = tk.Label(top, text="No file selected", fg="gray30")
        self.file_label.pack(side="left", padx=10)

        
        mid = tk.Frame(root, padx=8)
        mid.pack(fill="both", expand=True)
        self.canvas = tk.Canvas(mid, width=CANVAS_W, height=CANVAS_H, bg="white",
                                highlightthickness=1, highlightbackground="gray60")
        self.canvas.pack(side="left")

        right = tk.Frame(mid)
        right.pack(side="left", fill="both", expand=True, padx=(8, 0))
        tk.Label(right, text="Working / Steps", font=("Arial", 11, "bold")).pack(anchor="w")
        self.log = tk.Text(right, width=55, height=26, wrap="word", font=("Consolas", 9))
        scroll = tk.Scrollbar(right, command=self.log.yview)
        self.log.config(yscrollcommand=scroll.set)
        scroll.pack(side="right", fill="y")
        self.log.pack(side="left", fill="both", expand=True)

       
        self.result_label = tk.Label(root, text="Result: -", anchor="w", justify="left",
                                     font=("Arial", 10, "bold"), padx=8, pady=6, wraplength=1100)
        self.result_label.pack(fill="x")

        self.set_buttons(False)

    
    def set_buttons(self, on):
        state = "normal" if on else "disabled"
        for b in (self.btn_run, self.btn_step, self.btn_play, self.btn_reset):
            b.config(state=state)

    def write(self, text):
        self.log.insert("end", text + "\n")
        self.log.see("end")

    def to_canvas(self, p):
        x = 10 + p[0] * (CANVAS_W - 20) / COORD_MAX
        y = CANVAS_H - 10 - p[1] * (CANVAS_H - 20) / COORD_MAX
        return x, y

    def draw_points(self):
        self.canvas.delete("all")
        for p in self.data:
            x, y = self.to_canvas(p)
            self.canvas.create_oval(x - 2, y - 2, x + 2, y + 2, fill="steelblue", outline="")

    
    def open_file(self):
        path = filedialog.askopenfilename(title="Choose input file",
                                          filetypes=[("Text files", "*.txt")])
        if not path:
            return
        self.kind, self.data = read_file(path)
        self.file_label.config(text=path.split("/")[-1].split("\\")[-1])
        self.set_buttons(True)
        self.reset()

    def reset(self):
        self.playing = False
        self.btn_play.config(text="Play")
        self.steps = []
        self.index = 0
        self.log.delete("1.0", "end")
        self.result_label.config(text="Result: -")
        self.canvas.delete("all")

        if self.kind == "POINTS":
            self.draw_points()
            self.write("Loaded %d points." % len(self.data))
            closest_pair(self.data, self.steps)      # record the steps
        else:
            a, b = self.data
            self.canvas.create_text(CANVAS_W / 2, 40, text="Karatsuba Multiplication",
                                    font=("Arial", 14, "bold"))
            self.canvas.create_text(CANVAS_W / 2, 90, text="%d-digit  x  %d-digit" % (len(str(a)), len(str(b))),
                                    font=("Arial", 12))
            self.write("A = %s\n" % a)
            self.write("B = %s\n" % b)
            karatsuba(a, b, self.steps)              # record the steps
            self.canvas.create_text(CANVAS_W / 2, 140, text="Recursive steps: %d" % len(self.steps),
                                    font=("Arial", 11))
            self.canvas.create_text(CANVAS_W / 2, 180,
                                    text="ab = ac*10^(2m) + ((a+b)(c+d) - ac - bd)*10^m + bd",
                                    font=("Arial", 10))
        self.write("Total steps recorded: %d" % len(self.steps))
        self.write("Press 'Next Step' or 'Play' to watch it work.\n")

    # ---------- stepping ----------
    def next_step(self):
        if self.index >= len(self.steps):
            self.finish()
            return
        step = self.steps[self.index]
        self.index += 1
        if self.kind == "POINTS":
            self.show_point_step(step)
        else:
            depth, text = step
            self.write("%s[%d] %s" % ("  " * min(depth, 8), self.index, text))
        if self.index >= len(self.steps):
            self.finish()

    def show_point_step(self, step):
        self.canvas.delete("overlay")
        kind = step[0]
        if kind == "split":
            x = self.to_canvas((step[1], 0))[0]
            self.canvas.create_line(x, 0, x, CANVAS_H, fill="orange", dash=(4, 3), tags="overlay")
            self.write("[%d] DIVIDE: %d points split at x = %d" % (self.index, step[2], step[1]))
        elif kind == "base":
            self.write("[%d] BASE CASE: %d points, brute force, best = %.2f" % (self.index, len(step[1]), step[2][0]))
            self.draw_pair(step[2], "green")
        else:
            x = self.to_canvas((step[1], 0))[0]
            self.canvas.create_line(x, 0, x, CANVAS_H, fill="orange", dash=(4, 3), tags="overlay")
            self.write("[%d] COMBINE: strip has %d points, best = %.2f" % (self.index, step[3], step[2][0]))
            self.draw_pair(step[2], "green")

    def draw_pair(self, best, color):
        if best[1] is None:
            return
        x1, y1 = self.to_canvas(best[1])
        x2, y2 = self.to_canvas(best[2])
        self.canvas.create_line(x1, y1, x2, y2, fill=color, width=2, tags="overlay")
        for x, y in ((x1, y1), (x2, y2)):
            self.canvas.create_oval(x - 4, y - 4, x + 4, y + 4, outline=color, width=2, tags="overlay")

    def finish(self):
        self.playing = False
        self.btn_play.config(text="Play")
        self.show_result()

    def show_result(self):
        if self.kind == "POINTS":
            t = time.perf_counter()
            best = closest_pair(self.data, [])
            ms = (time.perf_counter() - t) * 1000
            check = brute_force(self.data)
            self.canvas.delete("overlay")
            self.draw_pair(best, "red")
            ok = abs(best[0] - check[0]) < 1e-9
            self.result_label.config(
                text="Closest pair: %s and %s   |   distance = %.4f   |   time = %.3f ms   |   matches brute force: %s"
                     % (best[1], best[2], best[0], ms, ok))
        else:
            a, b = self.data
            t = time.perf_counter()
            res = karatsuba(a, b, [])
            ms = (time.perf_counter() - t) * 1000
            self.write("\nProduct = %s" % res)
            self.result_label.config(
                text="Karatsuba time = %.3f ms   |   matches built-in a*b: %s   |   product has %d digits"
                     % (ms, res == a * b, len(str(res))))

    def run_all(self):
        self.reset()
        self.show_result()
        self.write("Ran the full algorithm instantly (%d steps)." % len(self.steps))

    def toggle_play(self):
        if self.playing:
            self.playing = False
            self.btn_play.config(text="Play")
        else:
            if self.index >= len(self.steps):
                self.reset()
            self.playing = True
            self.btn_play.config(text="Pause")
            self.play_loop()

    def play_loop(self):
        if self.playing:
            self.next_step()
            if self.playing:
                delay = 150 if self.kind == "POINTS" else 40
                self.root.after(delay, self.play_loop)



root = tk.Tk()
App(root)
root.mainloop()
