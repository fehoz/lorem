"""lorem - placeholder text generator with a built-in word list."""
import json
import os
import random
import sys
import tkinter as tk
from tkinter import ttk

NAME = "lorem"
WORDS = ("lorem ipsum dolor sit amet consectetur adipiscing elit sed do eiusmod tempor "
         "incididunt ut labore et dolore magna aliqua enim ad minim veniam quis nostrud "
         "exercitation ullamco laboris nisi aliquip ex ea commodo consequat duis aute irure "
         "in reprehenderit voluptate velit esse cillum fugiat nulla pariatur excepteur sint "
         "occaecat cupidatat non proident sunt culpa qui officia deserunt mollit anim id est "
         "laborum vitae pretium nibh ornare mauris lectus rutrum tortor facilisi gravida "
         "aenean sapien urna feugiat porta mattis cursus eros luctus nunc arcu tincidunt "
         "faucibus integer vehicula massa varius sagittis").split()
CLASSIC = "Lorem ipsum dolor sit amet, consectetur adipiscing elit"


def config_dir():
    base = os.environ.get("APPDATA") if sys.platform.startswith("win") else None
    base = base or os.path.join(os.path.expanduser("~"), ".config")
    path = os.path.join(base, NAME)
    os.makedirs(path, exist_ok=True)
    return path


def make_sentence(rng, lo=6, hi=14):
    n = rng.randint(lo, hi)
    words = [rng.choice(WORDS) for _ in range(n)]
    # Sprinkle a comma in longer sentences.
    if n > 8:
        pos = rng.randint(3, n - 3)
        words[pos] += ","
    return " ".join(words).capitalize() + "."


def make_paragraph(rng, sentences=None):
    count = sentences or rng.randint(3, 6)
    return " ".join(make_sentence(rng) for _ in range(count))


def generate(unit, count, classic=True, seed=None, html=False):
    if count < 1:
        raise ValueError("Count must be at least 1.")
    if count > 1000:
        raise ValueError("Count is capped at 1000.")
    rng = random.Random(seed)
    if unit == "words":
        words = [rng.choice(WORDS) for _ in range(count)]
        if classic:
            start = CLASSIC.lower().replace(",", "").split()
            words[:len(start)] = start[:count]
        return " ".join(words)
    if unit == "sentences":
        items = [make_sentence(rng) for _ in range(count)]
        if classic:
            items[0] = CLASSIC + "."
        return " ".join(items)
    if unit == "paragraphs":
        items = [make_paragraph(rng) for _ in range(count)]
        if classic:
            items[0] = CLASSIC + ". " + items[0].split(". ", 1)[-1]
        if html:
            return "\n".join("<p>%s</p>" % p for p in items)
        return "\n\n".join(items)
    raise ValueError("Unknown unit: %s" % unit)


class App:
    def __init__(self, root):
        self.root = root
        root.title("lorem")
        self.path = os.path.join(config_dir(), "settings.json")
        cfg = self.load()
        self.unit = tk.StringVar(value=cfg["unit"])
        self.count = tk.StringVar(value=str(cfg["count"]))
        self.classic = tk.BooleanVar(value=cfg["classic"])
        self.html = tk.BooleanVar(value=cfg["html"])
        self.status = tk.StringVar()
        self.build()
        self.generate()
        root.protocol("WM_DELETE_WINDOW", self.close)

    def load(self):
        cfg = {"unit": "paragraphs", "count": 3, "classic": True, "html": False}
        try:
            with open(self.path, encoding="utf-8") as f:
                data = json.load(f)
            for k in cfg:
                if k in data and type(data[k]) is type(cfg[k]):
                    cfg[k] = data[k]
        except (OSError, ValueError):
            pass
        if cfg["unit"] not in ("paragraphs", "sentences", "words"):
            cfg["unit"] = "paragraphs"
        return cfg

    def save(self):
        try:
            with open(self.path, "w", encoding="utf-8") as f:
                json.dump({"unit": self.unit.get(), "count": self.parse_count(default=3),
                           "classic": self.classic.get(), "html": self.html.get()}, f)
        except OSError:
            pass

    def parse_count(self, default=None):
        try:
            return int(self.count.get())
        except ValueError:
            return default

    def build(self):
        f = ttk.Frame(self.root, padding=10)
        f.pack(fill="both", expand=True)
        bar = ttk.Frame(f)
        bar.pack(fill="x")
        ttk.Label(bar, text="Generate").pack(side="left")
        ttk.Spinbox(bar, from_=1, to=1000, width=5, textvariable=self.count).pack(side="left", padx=4)
        ttk.Combobox(bar, textvariable=self.unit, width=11, state="readonly",
                     values=("paragraphs", "sentences", "words")).pack(side="left")
        ttk.Checkbutton(bar, text="Start with classic line", variable=self.classic).pack(side="left", padx=8)
        ttk.Checkbutton(bar, text="Wrap in <p>", variable=self.html).pack(side="left")
        bar2 = ttk.Frame(f)
        bar2.pack(fill="x", pady=6)
        ttk.Button(bar2, text="Generate (Ctrl+G)", command=self.generate).pack(side="left")
        ttk.Button(bar2, text="Copy (Ctrl+Shift+C)", command=self.copy).pack(side="left", padx=6)
        ttk.Button(bar2, text="Save as .txt (Ctrl+S)", command=self.save_file).pack(side="left")
        self.text = tk.Text(f, wrap="word", height=18, width=70)
        self.text.pack(fill="both", expand=True)
        ttk.Label(f, textvariable=self.status).pack(anchor="w", pady=(4, 0))
        r = self.root
        for mod in ("Control", "Command"):
            r.bind("<%s-g>" % mod, lambda e: self.generate())
            r.bind("<%s-Shift-C>" % mod, lambda e: self.copy())
            r.bind("<%s-s>" % mod, lambda e: self.save_file())
        r.bind("<Control-Return>", lambda e: self.generate())

    def generate(self):
        n = self.parse_count()
        if n is None:
            self.status.set("Count must be a whole number.")
            return
        try:
            out = generate(self.unit.get(), n, self.classic.get(), html=self.html.get())
        except ValueError as exc:
            self.status.set(str(exc))
            return
        self.text.delete("1.0", "end")
        self.text.insert("1.0", out)
        words = len(out.split())
        self.status.set("%d words, %d characters" % (words, len(out)))

    def copy(self):
        data = self.text.get("1.0", "end-1c")
        if not data:
            self.status.set("Nothing to copy.")
            return
        self.root.clipboard_clear()
        self.root.clipboard_append(data)
        self.status.set("Copied to clipboard.")

    def save_file(self):
        from tkinter import filedialog
        data = self.text.get("1.0", "end-1c")
        if not data:
            return
        path = filedialog.asksaveasfilename(defaultextension=".txt",
                                            filetypes=[("Text", "*.txt"), ("HTML", "*.html")])
        if path:
            try:
                with open(path, "w", encoding="utf-8") as f:
                    f.write(data)
                self.status.set("Saved " + os.path.basename(path))
            except OSError as exc:
                self.status.set("Save failed: %s" % exc)

    def close(self):
        self.save()
        self.root.destroy()


def main(_autoclose_ms=None):
    root = tk.Tk()
    App(root)
    if _autoclose_ms:
        root.after(_autoclose_ms, root.destroy)
    root.mainloop()


if __name__ == "__main__":
    main()
