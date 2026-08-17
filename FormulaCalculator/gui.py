import customtkinter as ctk
from database import FORMULA_DB

ctk.set_appearance_mode("Dark")


class FormulaCalculatorApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("FORMULA CALCULATOR FOR ENGINEERING SUBJECTS")
        self.geometry("1280x760")
        self.resizable(True, True)

        self.formula_db = FORMULA_DB
        self.current_subject = None

        self._build_top_navbar()
        self._build_main_portal()
        self.show_home_page()

    def _build_top_navbar(self):
        self.top_nav = ctk.CTkFrame(
            self, height=70, fg_color="#0F172A", corner_radius=0
        )
        self.top_nav.pack(side="top", fill="x")

        ctk.CTkLabel(
            self.top_nav,
            text="❖ Formula Calculator",
            font=ctk.CTkFont(family="Segoe UI", size=20, weight="bold"),
            text_color="#38BDF8",
        ).pack(side="left", padx=(25, 35), pady=12)

        nav_btns_frame = ctk.CTkFrame(self.top_nav, fg_color="transparent")
        nav_btns_frame.pack(side="left", fill="y", pady=12)

        self.btn_home = ctk.CTkButton(
            nav_btns_frame,
            text="🏠 Home",
            fg_color="transparent",
            hover_color="#1E293B",
            text_color="#F8FAFC",
            height=40,
            font=ctk.CTkFont(family="Segoe UI", size=14, weight="bold"),
            command=self.show_home_page,
        )
        self.btn_home.pack(side="left", padx=6)

        self.btn_physics = ctk.CTkButton(
            nav_btns_frame,
            text="⚛ Physics",
            fg_color="transparent",
            hover_color="#1E293B",
            text_color="#CBD5E1",
            height=40,
            font=ctk.CTkFont(family="Segoe UI", size=14, weight="bold"),
            command=lambda: self.select_subject("Engineering Physics"),
        )
        self.btn_physics.pack(side="left", padx=6)

        self.btn_lac = ctk.CTkButton(
            nav_btns_frame,
            text="📐 LA & C",
            fg_color="transparent",
            hover_color="#1E293B",
            text_color="#CBD5E1",
            height=40,
            font=ctk.CTkFont(family="Segoe UI", size=14, weight="bold"),
            command=lambda: self.select_subject("LA & C"),
        )
        self.btn_lac.pack(side="left", padx=6)

        self.btn_demo = ctk.CTkButton(
            nav_btns_frame,
            text="💡 Project Demo",
            fg_color="transparent",
            hover_color="#1E293B",
            text_color="#CBD5E1",
            height=40,
            font=ctk.CTkFont(family="Segoe UI", size=14, weight="bold"),
            command=self.show_demo_page,
        )
        self.btn_demo.pack(side="left", padx=6)

        self.btn_uses = ctk.CTkButton(
            nav_btns_frame,
            text="🎯 Applications",
            fg_color="transparent",
            hover_color="#1E293B",
            text_color="#CBD5E1",
            height=40,
            font=ctk.CTkFont(family="Segoe UI", size=14, weight="bold"),
            command=self.show_uses_page,
        )
        self.btn_uses.pack(side="left", padx=6)

        right_controls = ctk.CTkFrame(self.top_nav, fg_color="transparent")
        right_controls.pack(side="right", padx=25)

        ctk.CTkButton(
            right_controls,
            text="Exit Platform",
            fg_color="#EF4444",
            hover_color="#DC2626",
            width=110,
            height=36,
            font=ctk.CTkFont(family="Segoe UI", size=13, weight="bold"),
            command=self.destroy,
        ).pack(side="left")

    def _build_main_portal(self):
        self.main_frame = ctk.CTkFrame(self, fg_color="#0F172A", corner_radius=0)
        self.main_frame.pack(fill="both", expand=True, padx=25, pady=20)

        self.home_frame = ctk.CTkFrame(
            self.main_frame, fg_color="transparent"
        )
        home_card = ctk.CTkFrame(
            self.home_frame,
            fg_color="#1E293B",
            corner_radius=14,
            border_width=1,
            border_color="#334155",
        )
        home_card.pack(fill="both", expand=True, padx=5, pady=5)

        ctk.CTkLabel(
            home_card,
            text="🏠 WELCOME TO FORMULA CALCULATOR FOR ENGINEERING SUBJECTS",
            font=ctk.CTkFont(family="Segoe UI", size=20, weight="bold"),
            text_color="#38BDF8",
        ).pack(anchor="w", padx=30, pady=(25, 15))

        home_text = (
            "📌 PROJECT MOTIVATION:\n"
            "Traditional desktop calculators lack domain-specific engineering intelligence. Engineering students and professionals frequently perform multi-step computations across Physics and Linear Algebra where variable inputs change context.\n\n"
            "💡 ARCHITECTURAL SOLUTION:\n"
            "Formula Calculator bridges this gap by unifying computation, context-aware input mapping, dynamic equations, and instant execution into a zero-latency modern graphical suite."
        )
        ctk.CTkLabel(
            home_card,
            text=home_text,
            font=ctk.CTkFont(family="Segoe UI", size=15),
            text_color="#F8FAFC",
            justify="left",
            wraplength=980,
        ).pack(anchor="w", padx=30, pady=10)

        self.demo_frame = ctk.CTkFrame(
            self.main_frame, fg_color="transparent"
        )
        demo_card = ctk.CTkFrame(
            self.demo_frame,
            fg_color="#1E293B",
            corner_radius=14,
            border_width=1,
            border_color="#334155",
        )
        demo_card.pack(fill="both", expand=True, padx=5, pady=5)

        ctk.CTkLabel(
            demo_card,
            text="💡 PROJECT DEMO & CODE ARCHITECTURE",
            font=ctk.CTkFont(family="Segoe UI", size=24, weight="bold"),
            text_color="#38BDF8",
        ).pack(anchor="w", padx=30, pady=(25, 15))

        demo_text = (
            "1. Application Overview:\n"
            "• Formula Calculator for Engineering Subjects is a modern graphical desktop suite built using Python and CustomTkinter.\n"
            "• Restricted module scope focusing strictly on Physics Functions & Matrix operations."
            "\n2. ​Core Domains:\n"
            "•​Physics Module: Evaluates physical functions, mathematical models, and formula equations (e.g., kinematics, work-energy, fluid dynamics).\n"
            "• ​LA & C Module: Handles matrix-based operations, linear systems, vector spaces, and foundational calculus computations."
        )
        ctk.CTkLabel(
            demo_card,
            text=demo_text,
            font=ctk.CTkFont(family="Segoe UI", size=15),
            text_color="#F8FAFC",
            justify="left",
            wraplength=980,
        ).pack(anchor="w", padx=30, pady=10)

        self.uses_frame = ctk.CTkFrame(
            self.main_frame, fg_color="transparent"
        )
        uses_card = ctk.CTkFrame(
            self.uses_frame,
            fg_color="#1E293B",
            corner_radius=14,
            border_width=1,
            border_color="#334155",
        )
        uses_card.pack(fill="x", padx=5, pady=5)

        ctk.CTkLabel(
            uses_card,
            text="🎯 APPLICATION USES & PURPOSE",
            font=ctk.CTkFont(family="Segoe UI", size=22, weight="bold"),
            text_color="#34D399",
        ).pack(anchor="w", padx=30, pady=(20, 10))

        uses_text = (
            "1. Educational Computation Utility:\n"
            "• Serves as a targeted calculation platform for advanced matrix evaluations and physical function models."
        )
        ctk.CTkLabel(
            uses_card,
            text=uses_text,
            font=ctk.CTkFont(family="Segoe UI", size=14),
            text_color="#F8FAFC",
            justify="left",
            wraplength=980,
        ).pack(anchor="w", padx=30, pady=(0, 20))

        bottom_metrics_grid = ctk.CTkFrame(
            self.uses_frame, fg_color="transparent"
        )
        bottom_metrics_grid.pack(fill="both", expand=True, padx=5, pady=10)

        metric_items = [
            (
                "⚡ ENGINE PERFORMANCE",
                "Latency: 0ms (Local)\nProcessing: CPython",
                "#38BDF8",
            ),
            (
                "⚛ MODULE COVERAGE",
                "Physics Functions: 3\nMatrices: 3\nPrecision: 4-Decimal",
                "#34D399",
            ),
            (
                "🛡 RELIABILITY",
                "Zero Division Protection\nType Exception Handling",
                "#F59E0B",
            ),
        ]

        for title, text, color in metric_items:
            m_card = ctk.CTkFrame(
                bottom_metrics_grid,
                fg_color="#1E293B",
                corner_radius=12,
                border_width=1,
                border_color="#334155",
            )
            m_card.pack(side="left", fill="both", expand=True, padx=5)
            ctk.CTkLabel(
                m_card,
                text=title,
                font=ctk.CTkFont(family="Segoe UI", size=13, weight="bold"),
                text_color=color,
            ).pack(anchor="w", padx=20, pady=(15, 5))
            ctk.CTkLabel(
                m_card,
                text=text,
                font=ctk.CTkFont(family="Segoe UI", size=12),
                text_color="#CBD5E1",
                justify="left",
            ).pack(anchor="w", padx=20, pady=(0, 15))

        self.workspace_frame = ctk.CTkFrame(
            self.main_frame, fg_color="transparent"
        )

        self.step1_card = ctk.CTkFrame(
            self.workspace_frame,
            fg_color="#1E293B",
            corner_radius=14,
            border_width=1,
            border_color="#334155",
        )
        self.step1_card.pack(fill="x", padx=60, pady=(20, 15))

        f_form = ctk.CTkFrame(self.step1_card, fg_color="transparent")
        f_form.pack(padx=25, pady=20)

        ctk.CTkLabel(
            f_form,
            text="STEP 1: CHOOSE FORMULA TO EXECUTE",
            font=ctk.CTkFont(family="Segoe UI", size=14, weight="bold"),
            text_color="#38BDF8",
        ).pack(anchor="w", pady=(0, 10))

        self.formula_cb = ctk.CTkOptionMenu(
            f_form,
            values=[],
            width=380,
            height=46,
            fg_color="#0F172A",
            button_color="#2563EB",
            button_hover_color="#1D4ED8",
            dropdown_fg_color="#0F172A",
            dropdown_hover_color="#1E293B",
            dropdown_text_color="#F8FAFC",
            dropdown_font=ctk.CTkFont(family="Segoe UI", size=13, weight="bold"),
            text_color="#F8FAFC",
            font=ctk.CTkFont(family="Segoe UI", size=15, weight="bold"),
        )
        self.formula_cb.pack(side="left", padx=(0, 20))

        ctk.CTkButton(
            f_form,
            text="Load Execution Inputs ➔",
            fg_color="#2563EB",
            hover_color="#1D4ED8",
            height=46,
            font=ctk.CTkFont(family="Segoe UI", size=14, weight="bold"),
            command=self.load_formula_workspace,
        ).pack(side="left")

        self.split_grid = ctk.CTkFrame(
            self.workspace_frame, fg_color="transparent"
        )

        self.left_card = ctk.CTkFrame(
            self.split_grid,
            fg_color="#1E293B",
            corner_radius=14,
            border_width=1,
            border_color="#334155",
        )
        self.left_card.pack(side="left", fill="both", expand=True, padx=(0, 10))

        ctk.CTkLabel(
            self.left_card,
            text="STEP 2: EXECUTION INPUTS",
            font=ctk.CTkFont(family="Segoe UI", size=16, weight="bold"),
            text_color="#38BDF8",
        ).pack(anchor="w", padx=22, pady=(18, 12))

        self.lbl_v1 = ctk.CTkLabel(
            self.left_card,
            text="Value 1",
            font=ctk.CTkFont(family="Segoe UI", size=13, weight="bold"),
            text_color="#F8FAFC",
        )
        self.lbl_v1.pack(anchor="w", padx=22)

        self.ent_v1 = ctk.CTkEntry(
            self.left_card,
            placeholder_text="Enter value...",
            height=42,
            fg_color="#0F172A",
            border_color="#334155",
            text_color="#F8FAFC",
            font=ctk.CTkFont(family="Segoe UI", size=14),
        )
        self.ent_v1.pack(fill="x", padx=22, pady=(3, 12))

        self.lbl_v2 = ctk.CTkLabel(
            self.left_card,
            text="Value 2",
            font=ctk.CTkFont(family="Segoe UI", size=13, weight="bold"),
            text_color="#F8FAFC",
        )
        self.lbl_v2.pack(anchor="w", padx=22)

        self.ent_v2 = ctk.CTkEntry(
            self.left_card,
            placeholder_text="Enter value...",
            height=42,
            fg_color="#0F172A",
            border_color="#334155",
            text_color="#F8FAFC",
            font=ctk.CTkFont(family="Segoe UI", size=14),
        )
        self.ent_v2.pack(fill="x", padx=22, pady=(3, 18))

        btn_box = ctk.CTkFrame(self.left_card, fg_color="transparent")
        btn_box.pack(fill="x", padx=22, pady=5)

        ctk.CTkButton(
            btn_box,
            text="Execute Calculation",
            fg_color="#2563EB",
            hover_color="#1D4ED8",
            height=42,
            font=ctk.CTkFont(family="Segoe UI", size=14, weight="bold"),
            command=self.calculate,
        ).pack(side="left", fill="x", expand=True, padx=(0, 6))

        ctk.CTkButton(
            btn_box,
            text="Clear",
            fg_color="#334155",
            hover_color="#475569",
            text_color="#F8FAFC",
            height=42,
            font=ctk.CTkFont(family="Segoe UI", size=14, weight="bold"),
            command=self.clear_fields,
        ).pack(side="right", padx=(6, 0))

        self.out_card = ctk.CTkFrame(
            self.left_card,
            fg_color="#064E3B",
            border_color="#059669",
            border_width=1,
            corner_radius=10,
        )

        self.lbl_res = ctk.CTkLabel(
            self.out_card,
            text="Result: --",
            font=ctk.CTkFont(family="Segoe UI", size=20, weight="bold"),
            text_color="#34D399",
        )
        self.lbl_res.pack(pady=14)

        self.right_card = ctk.CTkFrame(
            self.split_grid,
            fg_color="#1E293B",
            corner_radius=14,
            border_width=1,
            border_color="#334155",
        )
        self.right_card.pack(
            side="right", fill="both", expand=True, padx=(10, 0)
        )

        ctk.CTkLabel(
            self.right_card,
            text="📖 FORMULA DOCUMENTATION",
            font=ctk.CTkFont(family="Segoe UI", size=16, weight="bold"),
            text_color="#38BDF8",
        ).pack(anchor="w", padx=22, pady=(18, 12))

        self.txt_def = ctk.CTkLabel(
            self.right_card,
            text="Description...",
            font=ctk.CTkFont(family="Segoe UI", size=14),
            text_color="#CBD5E1",
            wraplength=380,
            justify="left",
        )
        self.txt_def.pack(anchor="w", padx=22, pady=(0, 15))

        self.math_box = ctk.CTkFrame(
            self.right_card,
            fg_color="#0F172A",
            corner_radius=10,
            border_width=1,
            border_color="#334155",
        )
        self.math_box.pack(fill="x", padx=22, pady=5)

        ctk.CTkLabel(
            self.math_box,
            text="MATHEMATICAL FORMULA EQUATION",
            font=ctk.CTkFont(family="Segoe UI", size=11, weight="bold"),
            text_color="#94A3B8",
        ).pack(anchor="w", padx=14, pady=(10, 2))

        self.txt_math = ctk.CTkLabel(
            self.math_box,
            text="Equation",
            font=ctk.CTkFont(family="Segoe UI", size=22, weight="bold"),
            text_color="#38BDF8",
        )
        self.txt_math.pack(anchor="w", padx=14, pady=(0, 10))

        self.vars_box = ctk.CTkFrame(
            self.right_card,
            fg_color="#0F172A",
            corner_radius=10,
            border_width=1,
            border_color="#334155",
        )
        self.vars_box.pack(fill="x", padx=22, pady=10)

        ctk.CTkLabel(
            self.vars_box,
            text="VARIABLES REFERENCE",
            font=ctk.CTkFont(family="Segoe UI", size=11, weight="bold"),
            text_color="#34D399",
        ).pack(anchor="w", padx=14, pady=(8, 2))

        self.txt_vars = ctk.CTkLabel(
            self.vars_box,
            text="Variables info...",
            font=ctk.CTkFont(family="Segoe UI", size=12),
            text_color="#F8FAFC",
            justify="left",
            wraplength=360,
        )
        self.txt_vars.pack(anchor="w", padx=14, pady=(0, 10))

    def _reset_nav_styles(self):
        self.btn_home.configure(
            fg_color="transparent", text_color="#CBD5E1"
        )
        self.btn_physics.configure(
            fg_color="transparent", text_color="#CBD5E1"
        )
        self.btn_lac.configure(
            fg_color="transparent", text_color="#CBD5E1"
        )
        self.btn_demo.configure(
            fg_color="transparent", text_color="#CBD5E1"
        )
        self.btn_uses.configure(
            fg_color="transparent", text_color="#CBD5E1"
        )

    def show_home_page(self):
        self._reset_nav_styles()
        self.btn_home.configure(fg_color="#2563EB", text_color="#FFFFFF")
        self.demo_frame.pack_forget()
        self.uses_frame.pack_forget()
        self.workspace_frame.pack_forget()
        self.home_frame.pack(fill="both", expand=True)

    def show_demo_page(self):
        self._reset_nav_styles()
        self.btn_demo.configure(fg_color="#1E293B", text_color="#38BDF8")
        self.home_frame.pack_forget()
        self.uses_frame.pack_forget()
        self.workspace_frame.pack_forget()
        self.demo_frame.pack(fill="both", expand=True)

    def show_uses_page(self):
        self._reset_nav_styles()
        self.btn_uses.configure(fg_color="#1E293B", text_color="#34D399")
        self.home_frame.pack_forget()
        self.demo_frame.pack_forget()
        self.workspace_frame.pack_forget()
        self.uses_frame.pack(fill="both", expand=True)

    def select_subject(self, subject):
        self._reset_nav_styles()
        if subject == "Engineering Physics":
            self.btn_physics.configure(
                fg_color="#2563EB", text_color="#FFFFFF"
            )
        else:
            self.btn_lac.configure(fg_color="#2563EB", text_color="#FFFFFF")

        self.home_frame.pack_forget()
        self.demo_frame.pack_forget()
        self.uses_frame.pack_forget()
        self.split_grid.pack_forget()
        self.out_card.pack_forget()
        self.workspace_frame.pack(fill="both", expand=True)

        matching_formulas = [
            k for k, v in self.formula_db.items() if v["subject"] == subject
        ]
        self.formula_cb.configure(values=matching_formulas)
        if matching_formulas:
            self.formula_cb.set(matching_formulas[0])

    def load_formula_workspace(self):
        formula_name = self.formula_cb.get()
        info = self.formula_db.get(formula_name, {})
        if info:
            self.txt_def.configure(text=info["def"])
            self.txt_math.configure(text=info["math"])
            self.txt_vars.configure(text=info["vars"])
            self.lbl_v1.configure(text=info["label1"])
            self.lbl_v2.configure(text=info["label2"])
            self.clear_fields()
            self.out_card.pack_forget()
            self.split_grid.pack(fill="both", expand=True)

    def calculate(self):
        try:
            v1 = float(self.ent_v1.get())
            v2 = float(self.ent_v2.get())
        except ValueError:
            self.lbl_res.configure(text="Error: Enter valid numbers")
            self.out_card.pack(fill="x", padx=22, pady=(18, 22))
            return

        f_name = self.formula_cb.get()
        f_info = self.formula_db.get(f_name)

        if f_info:
            res = f_info["calc"](v1, v2)
            self.lbl_res.configure(text=f"Result: {res}")
            self.out_card.pack(fill="x", padx=22, pady=(18, 22))

    def clear_fields(self):
        self.ent_v1.delete(0, "end")
        self.ent_v2.delete(0, "end")
        self.lbl_res.configure(text="Result: --")
        self.out_card.pack_forget()