from matplotlib.figure import Figure

def autopct_if_big(pct):
    return f"{pct:.1f}%" if pct >= 6 else ""


def build_expense_pie(data, no_data_text: str):
    fig = Figure(figsize=(6.8, 3.8), dpi=100)
    ax = fig.add_subplot(111)

    if not data or sum(v for _, v in data) <= 0:
        ax.text(0.5, 0.5, no_data_text, ha="center", va="center")
        ax.axis("off")
        return fig

    labels = [c for c, _ in data]
    values = [v for _, v in data]
    total = sum(values)

    # --- Değişiklik Burada ---
    # center=(0, 0.15) parametresi eklendi.
    # Bu, pastanın merkezini Y ekseninde 0.15 birim yukarı kaydırır.
    wedges, _, _ = ax.pie(
        values,
        autopct=autopct_if_big,
        startangle=90,
        textprops={"fontsize": 9},
        center=(0, 0.35) 
    )
    # -------------------------

    legend_elements = [
        (wedges[i], labels[i]) 
        for i in range(len(values)) 
        if (values[i] / total * 100) >= 6
    ]

    if legend_elements:
        filtered_wedges, filtered_labels = zip(*legend_elements)
        ax.legend(
            filtered_wedges,
            filtered_labels,
            loc="upper center",
            bbox_to_anchor=(1.02, 0.5), # Legend konumu sabit kaldı
            frameon=False,
            fontsize=8,
        )

    ax.axis("equal")
    fig.subplots_adjust(right=0.78) # Çerçeve ayarı sabit kaldı

    return fig


def build_income_expense_bar(data, no_data_text: str, income_label: str, expense_label: str):
    fig = Figure(figsize=(7.2, 3.8), dpi=100)
    ax = fig.add_subplot(111)

    if not data:
        ax.text(0.5, 0.5, no_data_text, ha="center", va="center")
        ax.axis("off")
        return fig

    months = sorted(data.keys())
    incomes = [data[m]["income"] for m in months]
    expenses = [data[m]["expense"] for m in months]

    x = list(range(len(months)))

    ax.bar([i - 0.2 for i in x], incomes, width=0.4, label=income_label)
    ax.bar([i + 0.2 for i in x], expenses, width=0.4, label=expense_label)

    ax.set_xticks(x)
    ax.set_xticklabels(months, rotation=20, ha="right")

    ax.ticklabel_format(style="plain", axis="y")
    ax.tick_params(axis="y", labelsize=9)
    ax.tick_params(axis="x", labelsize=9)

    ax.margins(x=0.06)

    ax.legend(
        loc="upper center",
        bbox_to_anchor=(0.5, 1.18),
        ncol=2,
        frameon=False,
        fontsize=10,
    )

    fig.subplots_adjust(left=0.16, top=0.82)

    return fig