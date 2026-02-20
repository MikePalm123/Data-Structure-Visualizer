import tkinter as tk
from tkinter import messagebox
import random
from algorithms.binary_search import BinarySearchModel
from algorithms.linearsearch import LinearSearchModel
from algorithms.stack import StackModel
from algorithms.Queue import QueueModel

# ---------------- Configuration ---------------- #
ARRAY = sorted(random.sample(range(1, 100), 10))  # Sorted array
TARGET = random.choice(ARRAY)  # Random target
BOX_WIDTH = 50
BOX_HEIGHT = 50
BOX_SPACING = 10

# ---------------- Binary Search Visualizer ---------------- #
class BinarySearchVisualizer:
    def __init__(self, master):
        self.root = tk.Toplevel(master)
        self.root.title("Binary Search Visualizer")
        self.array = ARRAY
        self.target = TARGET
        self.model = BinarySearchModel(self.array, self.target)

        tk.Label(self.root, text=f"Target: {self.target}", font=("Arial", 14)).pack(pady=10)
        self.canvas = tk.Canvas(self.root, width=600, height=200)
        self.canvas.pack(pady=20)
        tk.Button(self.root, text="Step", command=self.step).pack(side="left", padx=10)
        tk.Button(self.root, text="Reset", command=self.reset).pack(side="right", padx=10)
        self.draw_array()

    def draw_array(self):
        self.canvas.delete("all")
        for i, value in enumerate(self.array):
            x0 = i * (BOX_WIDTH + BOX_SPACING) + BOX_SPACING
            y0 = 50
            x1 = x0 + BOX_WIDTH
            y1 = y0 + BOX_HEIGHT
            color = "lightblue"

            if self.model.mid is not None and i == self.model.mid:
                color = "orange"
            elif i == self.model.left and not self.model.done:
                color = "blue"
            elif i == self.model.right and not self.model.done:
                color = "red"
            elif self.model.left <= i <= self.model.right:
                color = "lightgreen"

            self.canvas.create_rectangle(x0, y0, x1, y1, fill=color, outline="black")
            self.canvas.create_text((x0 + x1)//2, (y0 + y1)//2, text=str(value), font=("Arial", 16))

    def step(self):
        if not self.model.done:
            self.model.step()
            self.draw_array()
        else:
            messagebox.showinfo("Done", f"Search completed. Mid: {self.model.mid}")

    def reset(self):
        self.model.reset()
        self.draw_array()

# ---------------- Linear Search Visualizer ---------------- #
class LinearSearchVisualizer:
    def __init__(self, master):
        self.root = tk.Toplevel(master)
        self.root.title("Linear Search Visualizer")
        self.array = ARRAY
        self.target = TARGET
        self.model = LinearSearchModel(self.array, self.target)

        tk.Label(self.root, text=f"Target: {self.target}", font=("Arial", 14)).pack(pady=10)
        self.canvas = tk.Canvas(self.root, width=600, height=200)
        self.canvas.pack(pady=20)
        tk.Button(self.root, text="Step", command=self.step).pack(side="left", padx=10)
        tk.Button(self.root, text="Reset", command=self.reset).pack(side="right", padx=10)
        self.draw_array()

    def draw_array(self):
        self.canvas.delete("all")
        for i, value in enumerate(self.array):
            x0 = i * (BOX_WIDTH + BOX_SPACING) + BOX_SPACING
            y0 = 50
            x1 = x0 + BOX_WIDTH
            y1 = y0 + BOX_HEIGHT
            color = "lightblue"

            if i == self.model.current_index and not self.model.done:
                color = "orange"
            elif i < self.model.current_index:
                color = "lightgreen"
            elif i > self.model.current_index:
                color = "lightgray"

            self.canvas.create_rectangle(x0, y0, x1, y1, fill=color, outline="black")
            self.canvas.create_text((x0 + x1)//2, (y0 + y1)//2, text=str(value), font=("Arial", 16))

    def step(self):
        self.model.step()
        self.draw_array()
        if self.model.done:
            if self.model.found:
                messagebox.showinfo("Found", f"Target {self.target} found at index {self.model.current_index-1}")
            else:
                messagebox.showinfo("Not Found", f"Target {self.target} not found in the array")

    def reset(self):
        self.model.reset()
        self.draw_array()

# ---------------- Stack Visualizer ---------------- #
class StackVisualizer:
    def __init__(self, master):
        self.root = tk.Toplevel(master)
        self.root.title("Stack Visualizer")
        self.model = StackModel()

        self.canvas = tk.Canvas(self.root, width=400, height=300)
        self.canvas.pack(pady=20)
        tk.Button(self.root, text="Push", command=self.push).pack(side="left", padx=10)
        tk.Button(self.root, text="Pop", command=self.pop).pack(side="right", padx=10)
        tk.Button(self.root, text="Peek", command=self.peek).pack(side="left", padx=10)
        self.draw_stack()

    def draw_stack(self):
        self.canvas.delete("all")
        for i, value in enumerate(reversed(self.model.stack)):
            x0 = 150
            y0 = 250 - i * (BOX_HEIGHT + BOX_SPACING)
            x1 = x0 + BOX_WIDTH
            y1 = y0 - BOX_HEIGHT
            self.canvas.create_rectangle(x0, y0, x1, y1, fill="lightblue", outline="black")
            self.canvas.create_text((x0 + x1)//2, (y0 + y1)//2, text=str(value), font=("Arial", 16))

    def push(self):
        value = random.randint(1, 100)
        self.model.push(value)
        self.draw_stack()

    def pop(self):
        self.model.pop()
        self.draw_stack()

    def peek(self):
        value = self.model.peek()
        messagebox.showinfo("Peek", f"Top of stack: {value}")

    def reset(self):
        self.model.reset()
        self.draw_stack()

# ---------------- Queue Visualizer ---------------- #
class QueueVisualizer:
    def __init__(self, master):
        self.root = tk.Toplevel(master)
        self.root.title("Queue Visualizer")
        self.model = QueueModel()

        self.canvas = tk.Canvas(self.root, width=400, height=300)
        self.canvas.pack(pady=20)
        tk.Button(self.root, text="Enqueue", command=self.enqueue).pack(side="left", padx=10)
        tk.Button(self.root, text="Dequeue", command=self.dequeue).pack(side="right", padx=10)
        tk.Button(self.root, text="Peek", command=self.peek).pack(side="left", padx=10)
        self.draw_queue()

    def draw_queue(self):
        self.canvas.delete("all")
        for i, value in enumerate(self.model.queue):
            x0 = 50 + i * (BOX_WIDTH + BOX_SPACING)
            y0 = 100
            x1 = x0 + BOX_WIDTH
            y1 = y0 + BOX_HEIGHT
            self.canvas.create_rectangle(x0, y0, x1, y1, fill="lightblue", outline="black")
            self.canvas.create_text((x0 + x1)//2, (y0 + y1)//2, text=str(value), font=("Arial", 16))

    def enqueue(self):
        value = random.randint(1, 100)
        self.model.enqueue(value)
        self.draw_queue()

    def dequeue(self):
        self.model.dequeue()
        self.draw_queue()

    def peek(self):
        value = self.model.peek()
        messagebox.showinfo("Peek", f"Front of queue: {value}")

    def reset(self):
        self.model.reset()
        self.draw_queue()

# ---------------- Launcher ---------------- #
class Launcher:
    def __init__(self, root):
        self.root = root
        self.root.title("Algorithm Visualizer Launcher")
        tk.Label(root, text="Select an Algorithm to Visualize", font=("Arial", 16)).pack(pady=20)
        tk.Button(root, text="Binary Search", command=lambda: BinarySearchVisualizer(root)).pack(pady=10)
        tk.Button(root, text="Linear Search", command=lambda: LinearSearchVisualizer(root)).pack(pady=10)
        tk.Button(root, text="Stack", command=lambda: StackVisualizer(root)).pack(pady=10)
        tk.Button(root, text="Queue", command=lambda: QueueVisualizer(root)).pack(pady=10)

# ---------------- Run Application ---------------- #
if __name__ == "__main__":
    root = tk.Tk()
    app = Launcher(root)
    root.mainloop()
