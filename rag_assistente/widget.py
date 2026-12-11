import ctypes
from ctypes import wintypes
import threading
import tkinter as tk
from tkinter import scrolledtext

import rag_core

HOTKEY_ID = 1
MOD_WIN = 0x0008
VK_Y = 0x59
WM_HOTKEY = 0x0312
PM_REMOVE = 0x0001


class FloatingRagWidget:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Assistente RAG • Fenabrave & Frota")
        self.root.configure(bg="#06111F")
        self.root.attributes("-topmost", True)
        self.root.overrideredirect(True)

        w, h = 480, 420
        sw = self.root.winfo_screenwidth()
        sh = self.root.winfo_screenheight()
        self.root.geometry(f"{w}x{h}+{sw - w - 28}+{sh - h - 72}")

        self._build_ui()
        self.visible = True
        self.con = None
        self.api_key = rag_core.load_api_key()

        threading.Thread(target=self._hotkey_loop, daemon=True).start()
        threading.Thread(target=self._init_db, daemon=True).start()

    def _build_ui(self):
        frame = tk.Frame(self.root, bg="#06111F", highlightbackground="#38BDF8", highlightthickness=1)
        frame.pack(fill="both", expand=True)

        header = tk.Frame(frame, bg="#0B1A2E", height=36)
        header.pack(fill="x")
        header.bind("<ButtonPress-1>", self._start_move)
        header.bind("<B1-Motion>", self._do_move)

        title = tk.Label(
            header,
            text="  RAG Fenabrave & Frota  (Win+Y • Esc oculta)",
            bg="#0B1A2E",
            fg="#F8FAFC",
            font=("Segoe UI", 9, "bold"),
        )
        title.pack(side="left", pady=6)
        title.bind("<ButtonPress-1>", self._start_move)
        title.bind("<B1-Motion>", self._do_move)

        close_btn = tk.Button(
            header,
            text="✕",
            command=self.hide,
            bg="#0B1A2E",
            fg="#94A3B8",
            bd=0,
            font=("Segoe UI", 10, "bold"),
            activebackground="#1E334D",
            activeforeground="#FFFFFF",
            cursor="hand2",
        )
        close_btn.pack(side="right", padx=8)

        self.status = tk.Label(
            frame,
            text="Carregando cache DuckDB...",
            bg="#06111F",
            fg="#34D399",
            font=("Segoe UI", 9),
            anchor="w",
            justify="left",
            wraplength=455,
        )
        self.status.pack(fill="x", padx=10, pady=(6, 2))

        self.chat = scrolledtext.ScrolledText(
            frame,
            wrap="word",
            bg="#0B1A2E",
            fg="#E2E8F0",
            insertbackground="#FFFFFF",
            font=("Segoe UI", 10),
            bd=0,
            padx=8,
            pady=8,
            state="disabled",
        )
        self.chat.pack(fill="both", expand=True, padx=10, pady=6)

        bottom = tk.Frame(frame, bg="#06111F")
        bottom.pack(fill="x", padx=10, pady=(0, 10))

        self.entry = tk.Entry(
            bottom,
            bg="#0F233D",
            fg="#FFFFFF",
            insertbackground="#FFFFFF",
            font=("Segoe UI", 10),
            bd=0,
        )
        self.entry.pack(side="left", fill="x", expand=True, ipady=7, padx=(0, 8))
        self.entry.bind("<Return>", lambda _e: self._on_send())
        self.root.bind("<Escape>", lambda _e: self.hide())

        self.send_btn = tk.Button(
            bottom,
            text="Perguntar",
            command=self._on_send,
            bg="#10B981",
            fg="#06111F",
            font=("Segoe UI", 10, "bold"),
            bd=0,
            padx=12,
            pady=6,
            cursor="hand2",
        )
        self.send_btn.pack(side="right")

    def _start_move(self, event):
        self._dx = event.x
        self._dy = event.y

    def _do_move(self, event):
        x = self.root.winfo_x() + event.x - self._dx
        y = self.root.winfo_y() + event.y - self._dy
        self.root.geometry(f"+{x}+{y}")

    def _init_db(self):
        try:
            self.con = rag_core.get_connection(load_frota=True)
            msg = "Pronto (Fenabrave + Frota carregados)."
            if not self.api_key:
                msg += " Defina GEMINI_API_KEY."
            self.root.after(0, lambda: self.status.config(text=msg))
        except Exception as exc:
            self.root.after(0, lambda: self.status.config(text=f"Erro ao carregar base: {exc}", fg="#F87171"))

    def _append(self, text: str):
        self.chat.config(state="normal")
        self.chat.insert("end", text + "\n\n")
        self.chat.see("end")
        self.chat.config(state="disabled")

    def _on_send(self):
        q = self.entry.get().strip()
        if not q or self.con is None:
            return
        self.entry.delete(0, "end")
        self._append(f"Você: {q}")
        self.status.config(text="Consultando dados + Gemini...", fg="#F59E0B")
        self.send_btn.config(state="disabled")

        def worker():
            try:
                res = rag_core.answer_question(q, self.con, self.api_key)
                self.root.after(0, lambda: self._append(f"RAG: {res['answer']}"))
                self.root.after(0, lambda: self.status.config(text="Pronto.", fg="#34D399"))
            except Exception as exc:
                self.root.after(0, lambda: self._append(f"Erro: {exc}"))
                self.root.after(0, lambda: self.status.config(text="Erro na consulta.", fg="#F87171"))
            finally:
                self.root.after(0, lambda: self.send_btn.config(state="normal"))

        threading.Thread(target=worker, daemon=True).start()

    def _hotkey_loop(self):
        user32 = ctypes.windll.user32
        ok = user32.RegisterHotKey(None, HOTKEY_ID, MOD_WIN, VK_Y)
        if not ok:
            self.root.after(0, lambda: self.status.config(text="Aviso: atalho Win+Y já está em uso.", fg="#F59E0B"))
            return
        try:
            msg = wintypes.MSG()
            while user32.GetMessageW(ctypes.byref(msg), None, 0, 0) > 0:
                if msg.message == WM_HOTKEY and msg.wParam == HOTKEY_ID:
                    self.root.after(0, self.toggle)
        finally:
            user32.UnregisterHotKey(None, HOTKEY_ID)

    def hide(self):
        self.root.withdraw()
        self.visible = False

    def show(self):
        self.root.deiconify()
        self.root.lift()
        self.root.attributes("-topmost", True)
        self.entry.focus_force()
        self.visible = True

    def toggle(self):
        if self.visible:
            self.hide()
        else:
            self.show()

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    FloatingRagWidget().run()
