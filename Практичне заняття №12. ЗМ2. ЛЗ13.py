import math
import random
import sys
import tkinter as tk
from tkinter import messagebox, ttk


class Lab12App:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("ЛПР №12 — Базова графіка (Python / Tkinter)")
        self.root.geometry("920x640")
        self.root.minsize(820, 560)


        self.anim_running = False
        self.anim_after_id = None
        self.anim_interval_ms = 500
        self.num = 0
        self.step_h = 30
        self.xpos = 2 * self.step_h
        self.ypos = 120
        self.h_men = 30
        self.r_head = 10
        self.r_head2 = self.r_head // 2
        self.revers = 1
        self.leg_len = int(self.step_h * 1.41)


        self.last_mouse_pt = None

        self._build_ui()
        self._init_animation_scene()


    def report_error(self, context: str, exc: Exception | str, show_popup: bool = False):
        message = f"[ПОМИЛКА | {context}]: {exc}"
        print(message, file=sys.stderr)
        if hasattr(self, "status_var"):
            self.status_var.set(message)
        if show_popup:
            messagebox.showerror("Помилка виконання", f"{context}\n\n{exc}")

    def clear_error(self):
        if hasattr(self, "status_var"):
            self.status_var.set("Готово. Введіть параметри або оберіть дію.")


    def _build_ui(self):
        try:
            self.notebook = ttk.Notebook(self.root)
            self.notebook.pack(fill=tk.BOTH, expand=True, padx=8, pady=(8, 4))

            self.tab1 = ttk.Frame(self.notebook)
            self.tab2 = ttk.Frame(self.notebook)
            self.tab3 = ttk.Frame(self.notebook)
            self.tab4 = ttk.Frame(self.notebook)
            self.tab5 = ttk.Frame(self.notebook)
            self.tab6 = ttk.Frame(self.notebook)

            self.notebook.add(self.tab1, text="Малювання пікселем і пером")
            self.notebook.add(self.tab2, text="Фігури")
            self.notebook.add(self.tab3, text="Стилі ліній")
            self.notebook.add(self.tab4, text="Синусоїди")
            self.notebook.add(self.tab5, text="Мультиплікація")
            self.notebook.add(self.tab6, text="Перо і кисть")

            self._setup_tab1()
            self._setup_tab2()
            self._setup_tab3()
            self._setup_tab4()
            self._setup_tab5()
            self._setup_tab6()


            bottom_bar = ttk.Frame(self.root)
            bottom_bar.pack(fill=tk.X, padx=8, pady=(0, 8))

            self.status_var = tk.StringVar(value="Готово. Введіть параметри або оберіть дію.")
            status_lbl = ttk.Label(
                bottom_bar,
                textvariable=self.status_var,
                foreground="#8b0000",
                anchor="w",
            )
            status_lbl.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))

            exit_btn = ttk.Button(bottom_bar, text="Вихід", command=self._on_exit)
            exit_btn.pack(side=tk.RIGHT)
        except Exception as e:
            self.report_error("Побудова інтерфейсу", e, show_popup=True)

    def _on_exit(self):
        try:
            if self.anim_after_id is not None:
                self.root.after_cancel(self.anim_after_id)
            self.root.destroy()
        except Exception as e:
            self.report_error("Вихід із програми", e, show_popup=True)


    def _setup_tab1(self):
        left_frame = ttk.Frame(self.tab1)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)

        self.canvas1 = tk.Canvas(
            left_frame,
            width=460,
            height=420,
            bg="#dcdad5",
            highlightthickness=1,
            highlightbackground="#555555",
        )
        self.canvas1.pack(fill=tk.BOTH, expand=True)
        self.canvas1.bind("<Button-1>", self._on_canvas1_click)

        ctrl = ttk.Frame(self.tab1)
        ctrl.pack(side=tk.RIGHT, fill=tk.Y, padx=(0, 12), pady=10)

        ttk.Label(ctrl, text="Параметр a (a > 0):").pack(anchor="w")
        self.entry_a = ttk.Entry(ctrl, width=16)
        self.entry_a.insert(0, "100")
        self.entry_a.pack(anchor="w", pady=(2, 10))

        ttk.Button(ctrl, text="Піксель", width=18, command=self._draw_astroid_pixels).pack(pady=4)
        ttk.Button(ctrl, text="Перо", width=18, command=self._draw_astroid_pen).pack(pady=4)

        rg_frame = ttk.LabelFrame(ctrl, text="Миша малює", padding=8)
        rg_frame.pack(fill=tk.X, pady=12)
        self.mouse_mode_var = tk.IntVar(value=0)
        ttk.Radiobutton(rg_frame, text="Точки", variable=self.mouse_mode_var, value=0).pack(anchor="w")
        ttk.Radiobutton(rg_frame, text="Відрізки", variable=self.mouse_mode_var, value=1).pack(anchor="w")

        ttk.Button(ctrl, text="Очистка", width=18, command=self._clear_canvas1).pack(pady=6)

    def _get_positive_float(self, entry: ttk.Entry, field_name: str) -> float:
        raw = entry.get().strip().replace(",", ".")
        if not raw:
            raise ValueError(f"Поле «{field_name}» не може бути порожнім.")
        val = float(raw)
        if math.isnan(val) or math.isinf(val) or val <= 0:
            raise ValueError(f"Параметр «{field_name}» має бути додатним скінченним числом.")
        return val

    def _draw_astroid_pixels(self):
        try:
            a = self._get_positive_float(self.entry_a, "Параметр a")
            w = self.canvas1.winfo_width() or 460
            h = self.canvas1.winfo_height() or 420
            cx, cy = w / 2.0, h / 2.0
            pi_val = 3.141563

            for i in range(181):
                angle = 2.0 * pi_val * i / 180.0
                px = a * (math.cos(angle) ** 3)
                py = a * (math.sin(angle) ** 3)
                x = int(cx + px)
                y = int(cy + py)
                self.canvas1.create_line(x, y, x + 1, y + 1, fill="blue")
            self.clear_error()
        except Exception as e:
            self.report_error("Малювання астроїди (Піксель)", e, show_popup=True)

    def _draw_astroid_pen(self):
        try:
            a = self._get_positive_float(self.entry_a, "Параметр a")
            w = self.canvas1.winfo_width() or 460
            h = self.canvas1.winfo_height() or 420
            cx, cy = w / 2.0, h / 2.0
            pi_val = 3.141563

            prev_x, prev_y = cx, cy
            for i in range(181):
                angle = 2.0 * pi_val * i / 180.0
                px = a * (math.cos(angle) ** 3)
                py = a * (math.sin(angle) ** 3)
                cur_x = cx + px
                cur_y = cy + py
                self.canvas1.create_line(prev_x, prev_y, cur_x, cur_y, fill="red", width=1)
                prev_x, prev_y = cur_x, cur_y
            self.clear_error()
        except Exception as e:
            self.report_error("Малювання астроїди (Перо)", e, show_popup=True)

    def _on_canvas1_click(self, event: tk.Event):
        try:
            if event.x < 0 or event.y < 0:
                raise ValueError("Некоректні координати кліку миші.")
            if self.mouse_mode_var.get() == 0:

                x, y = 0, 0
                while x + y < 300:
                    self.canvas1.create_line(x, y, x + 1, y + 1, fill="blue")
                    x += 3
                    y += 3
            else:

                if self.last_mouse_pt is None:
                    self.last_mouse_pt = (event.x, event.y)
                else:
                    x0, y0 = self.last_mouse_pt
                    self.canvas1.create_line(x0, y0, event.x, event.y, fill="red", width=1)
                    self.last_mouse_pt = (event.x, event.y)
            self.clear_error()
        except Exception as e:
            self.report_error("Обробка кліку на 1-й сторінці", e, show_popup=False)

    def _clear_canvas1(self):
        try:
            self.canvas1.delete("all")
            self.last_mouse_pt = None
            self.clear_error()
        except Exception as e:
            self.report_error("Очищення 1-ї сторінки", e, show_popup=True)


    def _setup_tab2(self):
        container = ttk.Frame(self.tab2, padding=10)
        container.pack(fill=tk.BOTH, expand=True)

        self.canvas2 = tk.Canvas(
            container,
            width=520,
            height=260,
            bg="white",
            highlightthickness=1,
            highlightbackground="#777777",
        )
        self.canvas2.pack(pady=(0, 12))

        ttk.Button(container, text="Показати", width=18, command=self._draw_figures).pack()

    def _draw_figures(self):
        try:
            c = self.canvas2
            c.delete("all")
            font_bold = ("Arial", 9, "bold")


            c.create_arc(10, 10, 90, 90, start=0, extent=180, style=tk.ARC, outline="black")
            c.create_text(50, 75, text="Arc", font=font_bold)


            c.create_arc(110, 10, 190, 90, start=0, extent=180, style=tk.CHORD, outline="black")
            c.create_text(150, 75, text="Chord", font=font_bold)


            c.create_oval(210, 10, 290, 50, outline="black")
            c.create_text(250, 75, text="Ellipse", font=font_bold)


            c.create_arc(310, 10, 390, 90, start=0, extent=180, style=tk.PIESLICE, outline="black")
            c.create_text(350, 75, text="Pie", font=font_bold)


            pts = [30, 150, 40, 130, 50, 140, 60, 130, 70, 150]
            c.create_polygon(pts, outline="black", fill="")
            c.create_text(50, 175, text="Polygon", font=font_bold)


            pts_shifted = [pts[i] + 100 if i % 2 == 0 else pts[i] for i in range(len(pts))]
            c.create_line(pts_shifted, fill="black")
            c.create_text(150, 175, text="Polyline", font=font_bold)


            c.create_rectangle(230, 120, 280, 160, outline="black")
            c.create_text(255, 175, text="Rectangle", font=font_bold)


            x1, y1, x2, y2, r = 330, 120, 380, 160, 10
            round_pts = [
                x1 + r, y1, x2 - r, y1, x2, y1, x2, y1 + r,
                x2, y2 - r, x2, y2, x2 - r, y2, x1 + r, y2,
                x1, y2, x1, y2 - r, x1, y1 + r, x1, y1,
            ]
            c.create_polygon(round_pts, smooth=True, outline="black", fill="")
            c.create_text(355, 175, text="RoundRect", font=font_bold)

            self.clear_error()
        except Exception as e:
            self.report_error("Малювання фігур", e, show_popup=True)


    def _setup_tab3(self):
        container = ttk.Frame(self.tab3, padding=10)
        container.pack(fill=tk.BOTH, expand=True)

        self.canvas3 = tk.Canvas(
            container,
            width=540,
            height=150,
            bg="white",
            highlightthickness=1,
            highlightbackground="#777777",
        )
        self.canvas3.pack(pady=(0, 12))

        ttk.Button(container, text="Показати", width=18, command=self._draw_line_styles).pack()

    def _draw_line_styles(self):
        try:
            self.canvas3.delete("all")

            styles = [
                ("psSolid", None, 1),
                ("psDash", (10, 5), 1),
                ("psDot", (2, 4), 1),
                ("psDashDot", (10, 4, 2, 4), 1),
                ("psDashDotDot", (10, 4, 2, 4, 2, 4), 1),
                ("psClear", None, 0),
                ("psInsideFrame", None, 2),
            ]
            w = self.canvas3.winfo_width() or 540
            for idx, (label, dash, width) in enumerate(styles, start=1):
                y = idx * 18
                self.canvas3.create_text(65, y, text=label, anchor="w", font=("Arial", 9, "bold"))
                if width > 0:
                    self.canvas3.create_line(150, y, w - 20, y, dash=dash, width=width, fill="black")
            self.clear_error()
        except Exception as e:
            self.report_error("Малювання стилів ліній", e, show_popup=True)


    def _setup_tab4(self):
        top = ttk.Frame(self.tab4, padding=10)
        top.pack(fill=tk.BOTH, expand=True)

        graphs = ttk.Frame(top)
        graphs.pack()

        left_box = ttk.Frame(graphs)
        left_box.pack(side=tk.LEFT, padx=10)
        ttk.Label(left_box, text="Пікселі", font=("Arial", 10, "bold")).pack()
        self.canvas4_px = tk.Canvas(left_box, width=260, height=220, bg="white", highlightthickness=1)
        self.canvas4_px.pack()

        right_box = ttk.Frame(graphs)
        right_box.pack(side=tk.LEFT, padx=10)
        ttk.Label(right_box, text="Пером", font=("Arial", 10, "bold")).pack()
        self.canvas4_pen = tk.Canvas(right_box, width=260, height=220, bg="white", highlightthickness=1)
        self.canvas4_pen.pack()

        params = ttk.Frame(top)
        params.pack(pady=8)
        ttk.Label(params, text="Кількість періодів:").pack(side=tk.LEFT)
        self.entry_periods = ttk.Entry(params, width=8)
        self.entry_periods.insert(0, "2")
        self.entry_periods.pack(side=tk.LEFT, padx=(4, 12))

        ttk.Label(params, text="Амплітуда (0.1..1.0):").pack(side=tk.LEFT)
        self.entry_amp = ttk.Entry(params, width=8)
        self.entry_amp.insert(0, "1.0")
        self.entry_amp.pack(side=tk.LEFT, padx=4)

        ttk.Button(top, text="Намалювати", width=18, command=self._draw_sinusoids).pack()

    def _draw_sinusoids(self):
        try:
            periods = self._get_positive_float(self.entry_periods, "Кількість періодів")
            amp = self._get_positive_float(self.entry_amp, "Амплітуда")
            if amp > 1.0:
                raise ValueError("Амплітуда не повинна перевищувати 1.0, щоб графік поміщався у вікні.")

            self.canvas4_px.delete("all")
            self.canvas4_pen.delete("all")

            w = self.canvas4_px.winfo_width() or 260
            h = self.canvas4_px.winfo_height() or 220
            pi_val = 3.14159

            prev_x, prev_y = None, None
            for px in range(w + 1):
                x_val = px * (2.0 * pi_val * periods) / w
                y_val = amp * math.sin(x_val)
                py = int(h - (y_val + 1.0) * h / 2.0)


                self.canvas4_px.create_line(px, py, px + 1, py + 1, fill="black")


                if prev_x is not None:
                    self.canvas4_pen.create_line(prev_x, prev_y, px, py, fill="black", width=1)
                prev_x, prev_y = px, py

            self.clear_error()
        except Exception as e:
            self.report_error("Побудова синусоїд", e, show_popup=True)


    def _setup_tab5(self):
        container = ttk.Frame(self.tab5, padding=10)
        container.pack(fill=tk.BOTH, expand=True)

        self.canvas5 = tk.Canvas(
            container,
            width=420,
            height=190,
            bg="white",
            highlightthickness=1,
            highlightbackground="#777777",
        )
        self.canvas5.pack(pady=(0, 10))

        ctrl = ttk.Frame(container)
        ctrl.pack()

        ttk.Label(ctrl, text="Інтервал (мс, >= 50):").pack(side=tk.LEFT)
        self.entry_interval = ttk.Entry(ctrl, width=8)
        self.entry_interval.insert(0, "500")
        self.entry_interval.pack(side=tk.LEFT, padx=(4, 12))

        ttk.Button(ctrl, text="Пуск/Стоп", width=16, command=self._toggle_animation).pack(side=tk.LEFT)

    def _init_animation_scene(self):
        try:
            w = self.canvas5.winfo_width() or 420
            self.canvas5.delete("ground")
            self.canvas5.create_line(0, self.ypos + 3, w, self.ypos + 3, fill="black", width=4, tags="ground")
            self._draw_stickman()
        except Exception as e:
            self.report_error("Ініціалізація сцени мультиплікації", e, show_popup=False)

    def _draw_stickman(self):
        self.canvas5.delete("actor")
        xpos = self.xpos
        ypos = self.ypos
        h_step = self.step_h
        h_men = self.h_men
        r_head = self.r_head
        r_head2 = self.r_head2
        revers = self.revers
        leg_len = self.leg_len

        if self.num == 0:
            y_head = ypos - h_step - h_men

            self.canvas5.create_line(xpos - h_step, ypos, xpos, ypos - h_step, fill="black", tags="actor")
            self.canvas5.create_line(xpos, ypos - h_step, xpos + h_step, ypos, fill="black", tags="actor")

            self.canvas5.create_line(xpos, ypos - h_step, xpos, y_head, fill="black", tags="actor")

            hx = xpos + revers * h_step
            self.canvas5.create_line(xpos, y_head + 4, hx, y_head - h_step, fill="black", tags="actor")
            self.canvas5.create_oval(
                hx - r_head2, y_head - h_step - r_head2,
                hx + r_head2, y_head - h_step + r_head2,
                outline="black", tags="actor"
            )
            self.canvas5.create_line(xpos, y_head + 4, hx, y_head + h_step, fill="black", tags="actor")
            self.canvas5.create_oval(
                hx - r_head2, y_head + h_step - r_head2,
                hx + r_head2, y_head + h_step + r_head2,
                outline="black", tags="actor"
            )

            self.canvas5.create_oval(
                xpos - r_head, y_head - 2 * r_head,
                xpos + r_head, y_head,
                outline="black", tags="actor"
            )
            self.canvas5.create_rectangle(
                xpos - r_head, y_head - 2 * r_head - 4,
                xpos + r_head, y_head - 2 * r_head - 1,
                outline="black", fill="gray", tags="actor"
            )
        else:
            y_head = ypos - leg_len - h_men
            self.canvas5.create_line(xpos, ypos, xpos, y_head, fill="black", tags="actor")
            hx = xpos + revers * leg_len
            self.canvas5.create_line(xpos, y_head + 4, hx, y_head + 4, fill="black", tags="actor")
            self.canvas5.create_oval(
                hx - r_head2, y_head + 4 - r_head2,
                hx + r_head2, y_head + 4 + r_head2,
                outline="black", tags="actor"
            )
            self.canvas5.create_oval(
                xpos - r_head, y_head - 2 * r_head,
                xpos + r_head, y_head,
                outline="black", tags="actor"
            )
            self.canvas5.create_rectangle(
                xpos - h_step // 2, y_head - 2 * r_head - 4,
                xpos + h_step // 2, y_head - 2 * r_head - 1,
                outline="black", fill="gray", tags="actor"
            )

    def _animation_step(self):
        try:
            w = self.canvas5.winfo_width() or 420
            if self.xpos >= w - self.step_h or self.xpos <= self.step_h:
                self.revers = -self.revers
            self.xpos += self.revers * self.step_h
            self.num = 1 - self.num
            self._draw_stickman()

            if self.anim_running:
                self.anim_after_id = self.root.after(self.anim_interval_ms, self._animation_step)
        except Exception as e:
            self.anim_running = False
            self.report_error("Крок мультиплікації", e, show_popup=True)

    def _toggle_animation(self):
        try:
            raw = self.entry_interval.get().strip()
            interval = int(raw)
            if interval < 50:
                raise ValueError("Інтервал таймера має бути не менше 50 мс.")
            self.anim_interval_ms = interval

            self.anim_running = not self.anim_running
            if self.anim_running:
                self._animation_step()
            elif self.anim_after_id is not None:
                self.root.after_cancel(self.anim_after_id)
                self.anim_after_id = None
            self.clear_error()
        except Exception as e:
            self.anim_running = False
            self.report_error("Керування анімацією (Пуск/Стоп)", e, show_popup=True)


    def _setup_tab6(self):
        left = ttk.Frame(self.tab6, padding=10)
        left.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        self.canvas6 = tk.Canvas(
            left,
            width=420,
            height=340,
            bg="white",
            highlightthickness=1,
            highlightbackground="#777777",
        )
        self.canvas6.pack(fill=tk.BOTH, expand=True)
        self.canvas6.bind("<Button-1>", self._on_canvas6_click)

        ttk.Button(left, text="Очистка", width=18, command=self._clear_canvas6).pack(pady=(8, 0))

        right = ttk.Frame(self.tab6, padding=10)
        right.pack(side=tk.RIGHT, fill=tk.Y)

        ttk.Label(right, text="Текст для дії «Текст»:").pack(anchor="w")
        self.entry_custom_text = ttk.Entry(right, width=24)
        self.entry_custom_text.insert(0, "Текст")
        self.entry_custom_text.pack(anchor="w", pady=(2, 8))


        rg_actions = ttk.LabelFrame(right, text="Дії", padding=6)
        rg_actions.pack(fill=tk.X, pady=4)
        self.action_var = tk.IntVar(value=0)
        for idx, text in enumerate(["Прямокутник", "Еліпс", "Текст", "Заливка"]):
            ttk.Radiobutton(rg_actions, text=text, variable=self.action_var, value=idx).pack(anchor="w")


        rg_brush = ttk.LabelFrame(right, text="Стилі кистей", padding=6)
        rg_brush.pack(fill=tk.X, pady=4)
        self.brush_var = tk.IntVar(value=0)
        for idx, text in enumerate(["bsSolid", "bsCross", "bsDiagCross", "bsVertical"]):
            ttk.Radiobutton(rg_brush, text=text, variable=self.brush_var, value=idx).pack(anchor="w")


        rg_pen = ttk.LabelFrame(right, text="Режими пера", padding=6)
        rg_pen.pack(fill=tk.X, pady=4)
        self.pen_mode_var = tk.IntVar(value=0)
        for idx, text in enumerate(["pmCopy", "pmXor", "pmNotXor"]):
            ttk.Radiobutton(rg_pen, text=text, variable=self.pen_mode_var, value=idx).pack(anchor="w")

    def _random_color_hex(self, base_rgb: tuple[int, int, int], sx: int, sy: int) -> str:
        r = (base_rgb[0] + sx * 2) % 256
        g = (base_rgb[1] + sy * 2) % 256
        b = (base_rgb[2] + (sx + sy)) % 256
        return f"#{r:02x}{g:02x}{b:02x}"

    def _apply_brush_stipple(self, brush_idx: int) -> str | None:

        mapping = {
            0: None,
            1: "gray50",
            2: "gray25",
            3: "gray75",
        }
        if brush_idx not in mapping:
            raise ValueError(f"Невідомий індекс стилю кисті: {brush_idx}")
        return mapping[brush_idx]

    def _on_canvas6_click(self, event: tk.Event):
        try:
            sx = random.randint(10, 99)
            sy = random.randint(10, 99)

            pen_idx = self.pen_mode_var.get()
            if pen_idx not in (0, 1, 2):
                raise ValueError(f"Некоректний режим пера: {pen_idx}")

            stipple = self._apply_brush_stipple(self.brush_var.get())
            fill_color = self._random_color_hex((40, 160, 60), sx, sy)
            outline_color = "black" if pen_idx == 0 else ("#aa00aa" if pen_idx == 1 else "#0055aa")
            line_width = 2 if pen_idx in (1, 2) else 1

            action = self.action_var.get()
            x, y = event.x, event.y

            if action == 0:
                self.canvas6.create_rectangle(
                    x, y, x + sx, y + sy,
                    fill=fill_color, outline=outline_color, width=line_width, stipple=stipple
                )
            elif action == 1:
                self.canvas6.create_oval(
                    x, y, x + sx, y + sy,
                    fill=fill_color, outline=outline_color, width=line_width, stipple=stipple
                )
            elif action == 2:
                custom_txt = self.entry_custom_text.get().strip()
                if not custom_txt:
                    raise ValueError("Введіть текст для відображення у полі «Текст для дії».")
                red_color = self._random_color_hex((200, 30, 30), sx, sy)
                self.canvas6.create_text(
                    x, y, text=custom_txt, fill=red_color, anchor="nw", font=("Arial", 10, "bold")
                )
            elif action == 3:

                red_fill = self._random_color_hex((220, 50, 50), sx, sy)
                self.canvas6.create_rectangle(
                    max(0, x - sx // 2),
                    max(0, y - sy // 2),
                    x + sx // 2,
                    y + sy // 2,
                    fill=red_fill,
                    outline=red_fill,
                    stipple=stipple,
                )
            else:
                raise ValueError(f"Невідома дія (RG2): {action}")

            self.clear_error()
        except Exception as e:
            self.report_error("Малювання на сторінці «Перо і кисть»", e, show_popup=True)

    def _clear_canvas6(self):
        try:
            self.canvas6.delete("all")
            self.canvas6.configure(bg="white")
            self.clear_error()
        except Exception as e:
            self.report_error("Очищення сторінки «Перо і кисть»", e, show_popup=True)


def main():
    try:
        root = tk.Tk()
        app = Lab12App(root)
        root.mainloop()
    except Exception as e:
        print(f"[КРИТИЧНА ПОМИЛКА ЗАПУСКУ]: {e}", file=sys.stderr)
        try:
            messagebox.showerror("Критична помилка", str(e))
        except Exception:
            pass


if __name__ == "__main__":
    main()