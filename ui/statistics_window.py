# ui/statistics_window.py
import tkinter as tk
from utils.colors import Colors
from utils.i18n import t

from services.statistics_service import StatisticsService

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from utils.charts import (
    build_expense_pie,
    build_income_expense_bar
)


class StatisticsView(tk.Frame):
    def __init__(self, parent, user: dict):
        super().__init__(parent, bg=Colors.BG_MAIN)
        self.user = user
        self.user_id = int(user.get("id"))
        self.service = StatisticsService()

        self._pie_canvas = None
        self._bar_canvas = None

        self._build_ui()
        self.refresh()

    def _build_ui(self):
        # Header
        header = tk.Frame(self, bg=Colors.BG_MAIN)
        header.pack(fill="x", padx=20, pady=(18, 8))

        # title = tk.Label(
        #     header,
        #     text=t("statistics_title"),
        #     bg=Colors.BG_MAIN,
        #     fg=Colors.TEXT_PRIMARY,
        #     font=("Segoe UI", 16, "bold"),
        # )
        # title.pack(side="left")

        # refresh_btn = tk.Button(
        #     header,
        #     text=t("refresh"),
        #     bg=Colors.BTN_SECONDARY,
        #     fg=Colors.TEXT_PRIMARY,
        #     activebackground=Colors.BTN_SECONDARY_ACTIVE,
        #     relief="flat",
        #     padx=14,
        #     pady=8,
        #     command=self.refresh,
        # )
        # refresh_btn.pack(side="right")

        # Summary cards
        self.summary_row = tk.Frame(self, bg=Colors.BG_MAIN)
        self.summary_row.pack(fill="x", padx=20, pady=(0, 14))

        self.card_income = self._create_card(self.summary_row, t("total_income"))
        self.card_expense = self._create_card(self.summary_row, t("total_expense"))
        self.card_net = self._create_card(self.summary_row, t("net"))

        self.card_income["frame"].pack(side="left", fill="x", expand=True, padx=(0, 10))
        self.card_expense["frame"].pack(side="left", fill="x", expand=True, padx=(0, 10))
        self.card_net["frame"].pack(side="left", fill="x", expand=True)

        # Charts row (grid ile oranlı düzen)
        charts = tk.Frame(self, bg=Colors.BG_MAIN)
        charts.pack(fill="both", expand=True, padx=20, pady=(0, 20))

        charts.grid_columnconfigure(0, weight=3)  # pie daha geniş
        charts.grid_columnconfigure(1, weight=2)  # bar
        charts.grid_rowconfigure(0, weight=1)

        # Pie container
        self.pie_container = tk.Frame(
            charts,
            bg=Colors.BG_CARD,
            highlightbackground=Colors.BORDER_LIGHT,
            highlightthickness=1,
        )
        self.pie_container.grid(row=0, column=0, sticky="nsew", padx=(0, 10))

        pie_title = tk.Label(
            self.pie_container,
            text=t("expense_by_category"),
            bg=Colors.BG_CARD,
            fg=Colors.TEXT_PRIMARY,
            font=("Segoe UI", 12, "bold"),
            wraplength=420,          # <-- kırpılma çözümü
            justify="left",
        )
        pie_title.pack(anchor="w", padx=16, pady=(12, 0))

        self.pie_canvas_host = tk.Frame(self.pie_container, bg=Colors.BG_CARD)
        self.pie_canvas_host.pack(fill="both", expand=True, padx=10, pady=10)

        # Bar container
        self.bar_container = tk.Frame(
            charts,
            bg=Colors.BG_CARD,
            highlightbackground=Colors.BORDER_LIGHT,
            highlightthickness=1,
        )
        self.bar_container.grid(row=0, column=1, sticky="nsew")

        bar_title = tk.Label(
            self.bar_container,
            text=t("monthly_income_expense"),
            bg=Colors.BG_CARD,
            fg=Colors.TEXT_PRIMARY,
            font=("Segoe UI", 12, "bold"),
            wraplength=360,          # <-- kırpılma çözümü
            justify="left",
        )
        bar_title.pack(anchor="w", padx=16, pady=(12, 0))

        self.bar_canvas_host = tk.Frame(self.bar_container, bg=Colors.BG_CARD)
        self.bar_canvas_host.pack(fill="both", expand=True, padx=10, pady=10)

    def _create_card(self, parent, title_text: str):
        card = tk.Frame(
            parent,
            bg=Colors.BG_CARD,
            highlightbackground=Colors.BORDER_LIGHT,
            highlightthickness=1,
        )
        card.pack_propagate(False)
        card.configure(height=86)

        title = tk.Label(
            card,
            text=title_text,
            bg=Colors.BG_CARD,
            fg=Colors.TEXT_SECONDARY,
            font=("Segoe UI", 10),
        )
        title.pack(anchor="w", padx=14, pady=(12, 0))

        value = tk.Label(
            card,
            text="0.00",
            bg=Colors.BG_CARD,
            fg=Colors.TEXT_PRIMARY,
            font=("Segoe UI", 16, "bold"),
        )
        value.pack(anchor="w", padx=14, pady=(6, 12))

        return {"frame": card, "value": value}

    def refresh(self):
        summary = self.service.get_summary(self.user_id)

        self.card_income["value"].config(
            text=f"{summary['total_income']:,.2f}",
            fg=Colors.INCOME_HINT,
        )
        self.card_expense["value"].config(
            text=f"{summary['total_expense']:,.2f}",
            fg=Colors.EXPENSE_HINT,
        )
        self.card_net["value"].config(
            text=f"{summary['net']:,.2f}",
            fg=Colors.INCOME_HINT if summary["net"] >= 0 else Colors.EXPENSE_HINT,
        )

        self._render_pie()
        self._render_bar()

    def _clear_host(self, host: tk.Frame, canvas_attr: str):
        canvas = getattr(self, canvas_attr)
        if canvas is not None:
            canvas.get_tk_widget().destroy()
            setattr(self, canvas_attr, None)
        for w in host.winfo_children():
            w.destroy()

    def _render_pie(self):
        self._clear_host(self.pie_canvas_host, "_pie_canvas")
        data = self.service.get_expense_by_category(self.user_id)

        fig = build_expense_pie(
            data=data,
            no_data_text=t("no_data"),
        )

        self._pie_canvas = FigureCanvasTkAgg(fig, master=self.pie_canvas_host)
        self._pie_canvas.draw()
        self._pie_canvas.get_tk_widget().pack(fill="both", expand=True)


    def _render_bar(self):
        self._clear_host(self.bar_canvas_host, "_bar_canvas")
        data = self.service.get_monthly_income_expense(self.user_id, months=6)

        fig = build_income_expense_bar(
            data=data,
            no_data_text=t("no_data"),
            income_label=t("income"),
            expense_label=t("expense"),
        )

        self._bar_canvas = FigureCanvasTkAgg(fig, master=self.bar_canvas_host)
        self._bar_canvas.draw()
        self._bar_canvas.get_tk_widget().pack(fill="both", expand=True)
