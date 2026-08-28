import customtkinter as ctk
from tkinter import ttk, messagebox
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


# ============================================================
# STOCK MARKET DATA
# Manually defined as required by CodeAlpha
# ============================================================

STOCKS = {
    "AAPL": {
        "name": "Apple Inc.",
        "price": 180.00
    },
    "TSLA": {
        "name": "Tesla Inc.",
        "price": 250.00
    },
    "MSFT": {
        "name": "Microsoft Corp.",
        "price": 420.00
    },
    "GOOGL": {
        "name": "Alphabet Inc.",
        "price": 140.00
    },
    "AMZN": {
        "name": "Amazon.com Inc.",
        "price": 170.00
    },
    "NVDA": {
        "name": "NVIDIA Corp.",
        "price": 120.00
    },
    "META": {
        "name": "Meta Platforms Inc.",
        "price": 500.00
    },
    "NFLX": {
        "name": "Netflix Inc.",
        "price": 650.00
    }
}


# ============================================================
# SAMPLE PORTFOLIO
# This gives the dashboard data when it first opens.
# ============================================================

portfolio = {
    "AAPL": {
        "quantity": 10,
        "purchase_price": 160.00
    },
    "TSLA": {
        "quantity": 5,
        "purchase_price": 220.00
    },
    "MSFT": {
        "quantity": 3,
        "purchase_price": 380.00
    },
    "NVDA": {
        "quantity": 10,
        "purchase_price": 100.00
    }
}


# ============================================================
# APPLICATION COLORS
# ============================================================

BG = "#0B0F19"
SIDEBAR = "#111827"
CARD = "#151D2E"
CARD_LIGHT = "#1C2638"
TEXT = "#F5F7FA"
MUTED = "#8B95A7"
GREEN = "#22C55E"
RED = "#EF4444"
BLUE = "#3B82F6"
BORDER = "#263247"


# ============================================================
# MAIN WINDOW
# ============================================================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()

app.title("StockPulse - Stock Portfolio Tracker")

app.geometry("1400x850")

app.minsize(1100, 700)

app.configure(fg_color=BG)


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def total_invested():
    """Calculate total amount originally invested."""

    total = 0

    for symbol, data in portfolio.items():

        total += (
            data["quantity"]
            * data["purchase_price"]
        )

    return total


def total_market_value():
    """Calculate current market value."""

    total = 0

    for symbol, data in portfolio.items():

        total += (
            data["quantity"]
            * STOCKS[symbol]["price"]
        )

    return total


def total_profit_loss():
    """Calculate total profit or loss."""

    return total_market_value() - total_invested()


def total_shares():
    """Calculate total number of shares."""

    return sum(
        data["quantity"]
        for data in portfolio.values()
    )


def profit_percentage():

    invested = total_invested()

    if invested == 0:
        return 0

    return (
        total_profit_loss()
        / invested
    ) * 100


def clear_content():

    for widget in content.winfo_children():
        widget.destroy()


# ============================================================
# SIDEBAR
# ============================================================

sidebar = ctk.CTkFrame(
    app,
    width=235,
    corner_radius=0,
    fg_color=SIDEBAR
)

sidebar.pack(
    side="left",
    fill="y"
)

sidebar.pack_propagate(False)


# Logo

ctk.CTkLabel(
    sidebar,
    text="◈  STOCKPULSE",
    font=ctk.CTkFont(
        size=23,
        weight="bold"
    ),
    text_color=TEXT
).pack(
    pady=(35, 8),
    padx=20
)


ctk.CTkLabel(
    sidebar,
    text="INVESTMENT TRACKER",
    font=ctk.CTkFont(
        size=9,
        weight="bold"
    ),
    text_color=MUTED
).pack(
    pady=(0, 35)
)


# ============================================================
# SIDEBAR BUTTON FUNCTION
# ============================================================

def create_sidebar_button(
    text,
    command
):

    button = ctk.CTkButton(
        sidebar,
        text=text,
        command=command,
        height=45,
        corner_radius=9,
        fg_color="transparent",
        hover_color=CARD_LIGHT,
        text_color=MUTED,
        anchor="w",
        font=ctk.CTkFont(
            size=14,
            weight="bold"
        )
    )

    button.pack(
        fill="x",
        padx=18,
        pady=4
    )

    return button


# ============================================================
# MAIN CONTENT AREA
# ============================================================

content = ctk.CTkFrame(
    app,
    fg_color=BG,
    corner_radius=0
)

content.pack(
    side="right",
    fill="both",
    expand=True
)


# ============================================================
# STAT CARD
# ============================================================

def create_stat_card(
    parent,
    title,
    value,
    subtitle,
    value_color=TEXT
):

    frame = ctk.CTkFrame(
        parent,
        fg_color=CARD,
        corner_radius=14
    )

    ctk.CTkLabel(
        frame,
        text=title,
        text_color=MUTED,
        font=ctk.CTkFont(
            size=10,
            weight="bold"
        )
    ).pack(
        anchor="w",
        padx=18,
        pady=(16, 3)
    )

    ctk.CTkLabel(
        frame,
        text=value,
        text_color=value_color,
        font=ctk.CTkFont(
            size=23,
            weight="bold"
        )
    ).pack(
        anchor="w",
        padx=18
    )

    ctk.CTkLabel(
        frame,
        text=subtitle,
        text_color=MUTED,
        font=ctk.CTkFont(size=10)
    ).pack(
        anchor="w",
        padx=18,
        pady=(3, 14)
    )

    return frame


# ============================================================
# DASHBOARD
# ============================================================

def dashboard():

    clear_content()

    # --------------------------------------------------------
    # HEADER
    # --------------------------------------------------------

    header = ctk.CTkFrame(
        content,
        fg_color="transparent"
    )

    header.pack(
        fill="x",
        padx=35,
        pady=(28, 5)
    )

    ctk.CTkLabel(
        header,
        text="Portfolio Overview",
        font=ctk.CTkFont(
            size=30,
            weight="bold"
        ),
        text_color=TEXT
    ).pack(
        side="left"
    )

    ctk.CTkLabel(
        header,
        text="●  Market Open",
        font=ctk.CTkFont(size=12),
        text_color=GREEN
    ).pack(
        side="right",
        pady=8
    )

    # --------------------------------------------------------
    # SUMMARY CARDS
    # --------------------------------------------------------

    cards = ctk.CTkFrame(
        content,
        fg_color="transparent"
    )

    cards.pack(
        fill="x",
        padx=35,
        pady=18
    )

    invested = total_invested()
    market_value = total_market_value()
    pnl = total_profit_loss()
    shares = total_shares()

    pnl_color = GREEN if pnl >= 0 else RED

    pnl_sign = "+" if pnl >= 0 else ""

    card1 = create_stat_card(
        cards,
        "TOTAL INVESTED",
        f"${invested:,.2f}",
        "Original investment"
    )

    card2 = create_stat_card(
        cards,
        "PORTFOLIO VALUE",
        f"${market_value:,.2f}",
        "Current market value"
    )

    card3 = create_stat_card(
        cards,
        "TOTAL P/L",
        f"{pnl_sign}${pnl:,.2f}",
        f"{pnl_sign}{profit_percentage():.2f}% return",
        pnl_color
    )

    card4 = create_stat_card(
        cards,
        "TOTAL SHARES",
        str(shares),
        f"{len(portfolio)} different holdings"
    )

    card1.pack(
        side="left",
        fill="both",
        expand=True,
        padx=(0, 6)
    )

    card2.pack(
        side="left",
        fill="both",
        expand=True,
        padx=6
    )

    card3.pack(
        side="left",
        fill="both",
        expand=True,
        padx=6
    )

    card4.pack(
        side="left",
        fill="both",
        expand=True,
        padx=(6, 0)
    )

    # --------------------------------------------------------
    # MIDDLE AREA
    # --------------------------------------------------------

    middle = ctk.CTkFrame(
        content,
        fg_color="transparent"
    )

    middle.pack(
        fill="both",
        expand=True,
        padx=35,
        pady=5
    )

    # --------------------------------------------------------
    # CHART
    # --------------------------------------------------------

    chart_frame = ctk.CTkFrame(
        middle,
        fg_color=CARD,
        corner_radius=14
    )

    chart_frame.pack(
        side="left",
        fill="both",
        expand=True,
        padx=(0, 8)
    )

    ctk.CTkLabel(
        chart_frame,
        text="Portfolio Allocation",
        font=ctk.CTkFont(
            size=18,
            weight="bold"
        ),
        text_color=TEXT
    ).pack(
        anchor="w",
        padx=20,
        pady=(18, 0)
    )

    ctk.CTkLabel(
        chart_frame,
        text="Distribution by current market value",
        font=ctk.CTkFont(size=11),
        text_color=MUTED
    ).pack(
        anchor="w",
        padx=20,
        pady=(2, 5)
    )

    create_allocation_chart(chart_frame)

    # --------------------------------------------------------
    # TOP HOLDINGS
    # --------------------------------------------------------

    holdings_frame = ctk.CTkFrame(
        middle,
        width=350,
        fg_color=CARD,
        corner_radius=14
    )

    holdings_frame.pack(
        side="right",
        fill="y",
        padx=(8, 0)
    )

    holdings_frame.pack_propagate(False)

    ctk.CTkLabel(
        holdings_frame,
        text="Top Holdings",
        font=ctk.CTkFont(
            size=18,
            weight="bold"
        ),
        text_color=TEXT
    ).pack(
        anchor="w",
        padx=20,
        pady=(18, 3)
    )

    ctk.CTkLabel(
        holdings_frame,
        text="Largest positions",
        font=ctk.CTkFont(size=11),
        text_color=MUTED
    ).pack(
        anchor="w",
        padx=20,
        pady=(0, 12)
    )

    if portfolio:

        sorted_holdings = sorted(
            portfolio.items(),
            key=lambda item:
            STOCKS[item[0]]["price"]
            * item[1]["quantity"],
            reverse=True
        )

        for symbol, data in sorted_holdings[:5]:

            value = (
                STOCKS[symbol]["price"]
                * data["quantity"]
            )

            row = ctk.CTkFrame(
                holdings_frame,
                fg_color=CARD_LIGHT,
                corner_radius=9
            )

            row.pack(
                fill="x",
                padx=15,
                pady=4
            )

            ctk.CTkLabel(
                row,
                text=symbol,
                font=ctk.CTkFont(
                    size=14,
                    weight="bold"
                ),
                text_color=TEXT
            ).pack(
                side="left",
                padx=12,
                pady=11
            )

            ctk.CTkLabel(
                row,
                text=f"${value:,.0f}",
                font=ctk.CTkFont(
                    size=13,
                    weight="bold"
                ),
                text_color=GREEN
            ).pack(
                side="right",
                padx=12
            )

    else:

        ctk.CTkLabel(
            holdings_frame,
            text="No holdings available",
            text_color=MUTED
        ).pack(
            expand=True
        )


# ============================================================
# PORTFOLIO ALLOCATION CHART
# ============================================================

def create_allocation_chart(parent):

    if not portfolio:

        ctk.CTkLabel(
            parent,
            text="Add investments to display the chart.",
            text_color=MUTED
        ).pack(
            expand=True
        )

        return

    labels = list(portfolio.keys())

    values = []

    for symbol in labels:

        value = (
            portfolio[symbol]["quantity"]
            * STOCKS[symbol]["price"]
        )

        values.append(value)

    figure = Figure(
        figsize=(6, 4),
        dpi=100,
        facecolor=CARD
    )

    axis = figure.add_subplot(111)

    axis.set_facecolor(CARD)

    axis.pie(
        values,
        labels=labels,
        autopct="%1.1f%%",
        startangle=90,
        textprops={
            "color": "white",
            "fontsize": 9
        }
    )

    canvas = FigureCanvasTkAgg(
        figure,
        master=parent
    )

    canvas.draw()

    canvas.get_tk_widget().pack(
        fill="both",
        expand=True,
        padx=15,
        pady=5
    )


# ============================================================
# ADD INVESTMENT WINDOW
# ============================================================

def add_stock_window():

    window = ctk.CTkToplevel(app)

    window.title("Add Investment")

    window.geometry("470x560")

    window.resizable(False, False)

    window.configure(
        fg_color=BG
    )

    window.grab_set()

    ctk.CTkLabel(
        window,
        text="Add Investment",
        font=ctk.CTkFont(
            size=26,
            weight="bold"
        ),
        text_color=TEXT
    ).pack(
        pady=(30, 5)
    )

    ctk.CTkLabel(
        window,
        text="Add a stock to your portfolio",
        font=ctk.CTkFont(size=12),
        text_color=MUTED
    ).pack(
        pady=(0, 25)
    )

    # --------------------------------------------------------
    # STOCK
    # --------------------------------------------------------

    ctk.CTkLabel(
        window,
        text="Stock Symbol",
        text_color=MUTED
    ).pack(
        anchor="w",
        padx=45
    )

    stock_box = ctk.CTkComboBox(
        window,
        values=list(STOCKS.keys()),
        width=380,
        height=42,
        corner_radius=8
    )

    stock_box.pack(
        pady=(5, 18)
    )

    stock_box.set("AAPL")

    # --------------------------------------------------------
    # CURRENT PRICE
    # --------------------------------------------------------

    current_price_label = ctk.CTkLabel(
        window,
        text="Current Price: $180.00",
        text_color=GREEN,
        font=ctk.CTkFont(
            size=14,
            weight="bold"
        )
    )

    current_price_label.pack(
        pady=(0, 18)
    )

    def update_current_price(choice):

        price = STOCKS[choice]["price"]

        current_price_label.configure(
            text=f"Current Price: ${price:,.2f}"
        )

    stock_box.configure(
        command=update_current_price
    )

    # --------------------------------------------------------
    # QUANTITY
    # --------------------------------------------------------

    ctk.CTkLabel(
        window,
        text="Quantity",
        text_color=MUTED
    ).pack(
        anchor="w",
        padx=45
    )

    quantity_entry = ctk.CTkEntry(
        window,
        width=380,
        height=42,
        placeholder_text="Example: 10"
    )

    quantity_entry.pack(
        pady=(5, 18)
    )

    # --------------------------------------------------------
    # PURCHASE PRICE
    # --------------------------------------------------------

    ctk.CTkLabel(
        window,
        text="Purchase Price Per Share",
        text_color=MUTED
    ).pack(
        anchor="w",
        padx=45
    )

    purchase_entry = ctk.CTkEntry(
        window,
        width=380,
        height=42,
        placeholder_text="Example: 165.50"
    )

    purchase_entry.pack(
        pady=(5, 20)
    )

    # --------------------------------------------------------
    # ADD FUNCTION
    # --------------------------------------------------------

    def add_investment():

        symbol = stock_box.get()

        # Quantity validation

        try:

            quantity = int(
                quantity_entry.get()
            )

            if quantity <= 0:
                raise ValueError

        except ValueError:

            messagebox.showerror(
                "Invalid Quantity",
                "Enter a valid quantity greater than zero."
            )

            return

        # Purchase price validation

        try:

            purchase_price = float(
                purchase_entry.get()
            )

            if purchase_price <= 0:
                raise ValueError

        except ValueError:

            messagebox.showerror(
                "Invalid Price",
                "Enter a valid purchase price."
            )

            return

        # Existing stock

        if symbol in portfolio:

            old_quantity = portfolio[symbol]["quantity"]

            old_price = portfolio[symbol]["purchase_price"]

            new_quantity = old_quantity + quantity

            new_average_price = (
                (
                    old_quantity * old_price
                )
                +
                (
                    quantity * purchase_price
                )
            ) / new_quantity

            portfolio[symbol]["quantity"] = new_quantity

            portfolio[symbol]["purchase_price"] = (
                new_average_price
            )

        else:

            portfolio[symbol] = {
                "quantity": quantity,
                "purchase_price": purchase_price
            }

        messagebox.showinfo(
            "Investment Added",
            f"{quantity} shares of {symbol} "
            f"added successfully."
        )

        window.destroy()

        dashboard()

    ctk.CTkButton(
        window,
        text="Add Investment",
        command=add_investment,
        width=380,
        height=45,
        corner_radius=9,
        fg_color=BLUE,
        hover_color="#2563EB",
        font=ctk.CTkFont(
            size=14,
            weight="bold"
        )
    ).pack(
        pady=15
    )


# ============================================================
# PORTFOLIO PAGE
# ============================================================

def portfolio_page():

    clear_content()

    # --------------------------------------------------------
    # HEADER
    # --------------------------------------------------------

    header = ctk.CTkFrame(
        content,
        fg_color="transparent"
    )

    header.pack(
        fill="x",
        padx=35,
        pady=(28, 5)
    )

    title_frame = ctk.CTkFrame(
        header,
        fg_color="transparent"
    )

    title_frame.pack(
        side="left"
    )

    ctk.CTkLabel(
        title_frame,
        text="My Portfolio",
        font=ctk.CTkFont(
            size=30,
            weight="bold"
        ),
        text_color=TEXT
    ).pack(
        anchor="w"
    )

    ctk.CTkLabel(
        title_frame,
        text="Track and manage your investments",
        font=ctk.CTkFont(size=12),
        text_color=MUTED
    ).pack(
        anchor="w"
    )

    ctk.CTkButton(
        header,
        text="+  Add Investment",
        command=add_stock_window,
        width=170,
        height=42,
        corner_radius=9,
        fg_color=BLUE,
        hover_color="#2563EB",
        font=ctk.CTkFont(
            size=13,
            weight="bold"
        )
    ).pack(
        side="right"
    )

    # --------------------------------------------------------
    # SUMMARY
    # --------------------------------------------------------

    summary = ctk.CTkFrame(
        content,
        fg_color="transparent"
    )

    summary.pack(
        fill="x",
        padx=35,
        pady=18
    )

    invested = total_invested()
    value = total_market_value()
    pnl = total_profit_loss()

    pnl_color = GREEN if pnl >= 0 else RED

    create_stat_card(
        summary,
        "INVESTED CAPITAL",
        f"${invested:,.2f}",
        "Total purchase cost"
    ).pack(
        side="left",
        fill="both",
        expand=True,
        padx=5
    )

    create_stat_card(
        summary,
        "MARKET VALUE",
        f"${value:,.2f}",
        "Current value"
    ).pack(
        side="left",
        fill="both",
        expand=True,
        padx=5
    )

    create_stat_card(
        summary,
        "PROFIT / LOSS",
        f"{'+' if pnl >= 0 else ''}${pnl:,.2f}",
        f"{profit_percentage():.2f}% return",
        pnl_color
    ).pack(
        side="left",
        fill="both",
        expand=True,
        padx=5
    )

    # --------------------------------------------------------
    # TOOLBAR
    # --------------------------------------------------------

    toolbar = ctk.CTkFrame(
        content,
        fg_color=CARD,
        corner_radius=12,
        height=62
    )

    toolbar.pack(
        fill="x",
        padx=35,
        pady=(0, 12)
    )

    toolbar.pack_propagate(False)

    search_entry = ctk.CTkEntry(
        toolbar,
        width=280,
        height=38,
        placeholder_text="🔍  Search stocks..."
    )

    search_entry.pack(
        side="left",
        padx=15,
        pady=12
    )

    filter_box = ctk.CTkComboBox(
        toolbar,
        values=[
            "All Holdings",
            "Highest Value",
            "Lowest Value",
            "Highest Profit",
            "A-Z"
        ],
        width=170,
        height=38
    )

    filter_box.set(
        "All Holdings"
    )

    filter_box.pack(
        side="left",
        padx=5
    )

    # --------------------------------------------------------
    # TABLE
    # --------------------------------------------------------

    table_container = ctk.CTkFrame(
        content,
        fg_color=CARD,
        corner_radius=14
    )

    table_container.pack(
        fill="both",
        expand=True,
        padx=35,
        pady=(0, 25)
    )

    # --------------------------------------------------------
    # TABLE HEADER
    # --------------------------------------------------------

    table_header = ctk.CTkFrame(
        table_container,
        fg_color=CARD_LIGHT,
        height=48,
        corner_radius=8
    )

    table_header.pack(
        fill="x",
        padx=12,
        pady=12
    )

    table_header.pack_propagate(False)

    header_positions = [
        ("ASSET", 0.02),
        ("QTY", 0.22),
        ("BUY PRICE", 0.31),
        ("CURRENT", 0.43),
        ("VALUE", 0.55),
        ("P/L", 0.67),
        ("RETURN", 0.78),
        ("ACTION", 0.90)
    ]

    for text, position in header_positions:

        ctk.CTkLabel(
            table_header,
            text=text,
            text_color=MUTED,
            font=ctk.CTkFont(
                size=9,
                weight="bold"
            )
        ).place(
            relx=position,
            rely=0.5,
            anchor="w"
        )

    # --------------------------------------------------------
    # ROWS
    # --------------------------------------------------------

    rows_frame = ctk.CTkScrollableFrame(
        table_container,
        fg_color="transparent"
    )

    rows_frame.pack(
        fill="both",
        expand=True,
        padx=12,
        pady=(0, 12)
    )

    def display_rows():

        for widget in rows_frame.winfo_children():
            widget.destroy()

        search_text = (
            search_entry.get()
            .upper()
            .strip()
        )

        selected_filter = filter_box.get()

        items = list(
            portfolio.items()
        )

        # Search

        if search_text:

            items = [
                item
                for item in items
                if search_text in item[0]
                or search_text in STOCKS[
                    item[0]
                ]["name"].upper()
            ]

        # Sorting

        if selected_filter == "Highest Value":

            items.sort(
                key=lambda item:
                STOCKS[item[0]]["price"]
                * item[1]["quantity"],
                reverse=True
            )

        elif selected_filter == "Lowest Value":

            items.sort(
                key=lambda item:
                STOCKS[item[0]]["price"]
                * item[1]["quantity"]
            )

        elif selected_filter == "Highest Profit":

            items.sort(
                key=lambda item:
                (
                    STOCKS[item[0]]["price"]
                    - item[1]["purchase_price"]
                )
                * item[1]["quantity"],
                reverse=True
            )

        elif selected_filter == "A-Z":

            items.sort(
                key=lambda item: item[0]
            )

        if not items:

            ctk.CTkLabel(
                rows_frame,
                text="No investments found",
                text_color=MUTED,
                font=ctk.CTkFont(size=14)
            ).pack(
                pady=60
            )

            return

        # ----------------------------------------------------
        # CREATE ROWS
        # ----------------------------------------------------

        for symbol, data in items:

            quantity = data["quantity"]

            purchase_price = data[
                "purchase_price"
            ]

            current_price = STOCKS[
                symbol
            ]["price"]

            market_value = (
                quantity
                * current_price
            )

            invested_value = (
                quantity
                * purchase_price
            )

            pnl = (
                market_value
                - invested_value
            )

            if invested_value != 0:

                return_percent = (
                    pnl
                    / invested_value
                ) * 100

            else:

                return_percent = 0

            pnl_color = (
                GREEN
                if pnl >= 0
                else RED
            )

            pnl_sign = (
                "+"
                if pnl >= 0
                else ""
            )

            # ------------------------------------------------
            # ROW
            # ------------------------------------------------

            row = ctk.CTkFrame(
                rows_frame,
                fg_color=CARD_LIGHT,
                height=75,
                corner_radius=10
            )

            row.pack(
                fill="x",
                pady=4
            )

            row.pack_propagate(False)

            # ------------------------------------------------
            # ASSET
            # ------------------------------------------------

            asset_frame = ctk.CTkFrame(
                row,
                fg_color="transparent"
            )

            asset_frame.place(
                relx=0.02,
                rely=0.5,
                anchor="w"
            )

            ctk.CTkLabel(
                asset_frame,
                text=symbol,
                text_color=TEXT,
                font=ctk.CTkFont(
                    size=14,
                    weight="bold"
                )
            ).pack(
                anchor="w"
            )

            ctk.CTkLabel(
                asset_frame,
                text=STOCKS[
                    symbol
                ]["name"],
                text_color=MUTED,
                font=ctk.CTkFont(
                    size=9
                )
            ).pack(
                anchor="w"
            )

            # ------------------------------------------------
            # QUANTITY
            # ------------------------------------------------

            ctk.CTkLabel(
                row,
                text=str(quantity),
                text_color=TEXT
            ).place(
                relx=0.22,
                rely=0.5,
                anchor="center"
            )

            # ------------------------------------------------
            # BUY PRICE
            # ------------------------------------------------

            ctk.CTkLabel(
                row,
                text=f"${purchase_price:,.2f}",
                text_color=TEXT
            ).place(
                relx=0.35,
                rely=0.5,
                anchor="center"
            )

            # ------------------------------------------------
            # CURRENT PRICE
            # ------------------------------------------------

            ctk.CTkLabel(
                row,
                text=f"${current_price:,.2f}",
                text_color=TEXT
            ).place(
                relx=0.46,
                rely=0.5,
                anchor="center"
            )

            # ------------------------------------------------
            # VALUE
            # ------------------------------------------------

            ctk.CTkLabel(
                row,
                text=f"${market_value:,.2f}",
                text_color=TEXT,
                font=ctk.CTkFont(
                    size=12,
                    weight="bold"
                )
            ).place(
                relx=0.57,
                rely=0.5,
                anchor="center"
            )

            # ------------------------------------------------
            # P/L
            # ------------------------------------------------

            ctk.CTkLabel(
                row,
                text=f"{pnl_sign}${abs(pnl):,.2f}",
                text_color=pnl_color,
                font=ctk.CTkFont(
                    size=12,
                    weight="bold"
                )
            ).place(
                relx=0.68,
                rely=0.5,
                anchor="center"
            )

            # ------------------------------------------------
            # RETURN
            # ------------------------------------------------

            ctk.CTkLabel(
                row,
                text=f"{pnl_sign}{return_percent:.1f}%",
                text_color=pnl_color,
                font=ctk.CTkFont(
                    size=12,
                    weight="bold"
                )
            ).place(
                relx=0.79,
                rely=0.5,
                anchor="center"
            )

            # ------------------------------------------------
            # REMOVE
            # ------------------------------------------------

            def remove_stock(
                stock=symbol
            ):

                answer = messagebox.askyesno(
                    "Remove Investment",
                    f"Remove {stock} from your portfolio?"
                )

                if answer:

                    del portfolio[stock]

                    display_rows()

            ctk.CTkButton(
                row,
                text="Remove",
                command=remove_stock,
                width=70,
                height=28,
                corner_radius=7,
                fg_color="#3A1D25",
                hover_color="#5A2532",
                text_color="#F87171",
                font=ctk.CTkFont(
                    size=9,
                    weight="bold"
                )
            ).place(
                relx=0.94,
                rely=0.5,
                anchor="center"
            )

    # --------------------------------------------------------
    # LIVE SEARCH
    # --------------------------------------------------------

    search_entry.bind(
        "<KeyRelease>",
        lambda event: display_rows()
    )

    filter_box.configure(
        command=lambda choice:
        display_rows()
    )

    display_rows()


# ============================================================
# MARKET WATCH PAGE
# ============================================================

def markets_page():

    clear_content()

    ctk.CTkLabel(
        content,
        text="Market Watch",
        font=ctk.CTkFont(
            size=30,
            weight="bold"
        ),
        text_color=TEXT
    ).pack(
        anchor="w",
        padx=35,
        pady=(28, 5)
    )

    ctk.CTkLabel(
        content,
        text="Available stocks and manually defined market prices",
        font=ctk.CTkFont(size=12),
        text_color=MUTED
    ).pack(
        anchor="w",
        padx=35,
        pady=(0, 20)
    )

    for symbol, data in STOCKS.items():

        card = ctk.CTkFrame(
            content,
            fg_color=CARD,
            corner_radius=11,
            height=62
        )

        card.pack(
            fill="x",
            padx=35,
            pady=4
        )

        card.pack_propagate(False)

        ctk.CTkLabel(
            card,
            text=symbol,
            width=75,
            anchor="w",
            text_color=TEXT,
            font=ctk.CTkFont(
                size=15,
                weight="bold"
            )
        ).pack(
            side="left",
            padx=20
        )

        ctk.CTkLabel(
            card,
            text=data["name"],
            text_color=MUTED
        ).pack(
            side="left"
        )

        ctk.CTkLabel(
            card,
            text=f"${data['price']:,.2f}",
            text_color=GREEN,
            font=ctk.CTkFont(
                size=14,
                weight="bold"
            )
        ).pack(
            side="right",
            padx=25
        )


# ============================================================
# ANALYTICS PAGE
# ============================================================

def analytics_page():

    clear_content()

    ctk.CTkLabel(
        content,
        text="Portfolio Analytics",
        font=ctk.CTkFont(
            size=30,
            weight="bold"
        ),
        text_color=TEXT
    ).pack(
        anchor="w",
        padx=35,
        pady=(28, 5)
    )

    ctk.CTkLabel(
        content,
        text="Detailed performance information",
        font=ctk.CTkFont(size=12),
        text_color=MUTED
    ).pack(
        anchor="w",
        padx=35,
        pady=(0, 20)
    )

    invested = total_invested()
    market_value = total_market_value()
    pnl = total_profit_loss()

    # --------------------------------------------------------
    # ANALYTICS CARDS
    # --------------------------------------------------------

    cards = ctk.CTkFrame(
        content,
        fg_color="transparent"
    )

    cards.pack(
        fill="x",
        padx=35
    )

    create_stat_card(
        cards,
        "INVESTED CAPITAL",
        f"${invested:,.2f}",
        "Original investment"
    ).pack(
        side="left",
        fill="both",
        expand=True,
        padx=5
    )

    create_stat_card(
        cards,
        "CURRENT VALUE",
        f"${market_value:,.2f}",
        "Current portfolio value"
    ).pack(
        side="left",
        fill="both",
        expand=True,
        padx=5
    )

    create_stat_card(
        cards,
        "TOTAL RETURN",
        f"{'+' if pnl >= 0 else ''}${pnl:,.2f}",
        f"{profit_percentage():.2f}%",
        GREEN if pnl >= 0 else RED
    ).pack(
        side="left",
        fill="both",
        expand=True,
        padx=5
    )

    # --------------------------------------------------------
    # DETAILS
    # --------------------------------------------------------

    details = ctk.CTkFrame(
        content,
        fg_color=CARD,
        corner_radius=14
    )

    details.pack(
        fill="x",
        padx=35,
        pady=25
    )

    ctk.CTkLabel(
        details,
        text="Portfolio Statistics",
        font=ctk.CTkFont(
            size=18,
            weight="bold"
        ),
        text_color=TEXT
    ).pack(
        anchor="w",
        padx=20,
        pady=(18, 15)
    )

    statistics = [
        (
            "Number of Holdings",
            str(len(portfolio))
        ),
        (
            "Total Shares",
            str(total_shares())
        ),
        (
            "Average Return",
            f"{profit_percentage():.2f}%"
        ),
        (
            "Portfolio Value",
            f"${market_value:,.2f}"
        )
    ]

    for name, value in statistics:

        row = ctk.CTkFrame(
            details,
            fg_color=CARD_LIGHT,
            corner_radius=8
        )

        row.pack(
            fill="x",
            padx=15,
            pady=4
        )

        ctk.CTkLabel(
            row,
            text=name,
            text_color=MUTED
        ).pack(
            side="left",
            padx=15,
            pady=10
        )

        ctk.CTkLabel(
            row,
            text=value,
            text_color=TEXT,
            font=ctk.CTkFont(
                size=13,
                weight="bold"
            )
        ).pack(
            side="right",
            padx=15
        )


# ============================================================
# SAVE PORTFOLIO
# ============================================================

def save_portfolio():

    try:

        with open(
            "portfolio.txt",
            "w",
            encoding="utf-8"
        ) as file:

            file.write(
                "STOCKPULSE PORTFOLIO REPORT\n"
            )

            file.write(
                "=" * 70 + "\n\n"
            )

            for symbol, data in portfolio.items():

                quantity = data[
                    "quantity"
                ]

                purchase_price = data[
                    "purchase_price"
                ]

                current_price = STOCKS[
                    symbol
                ]["price"]

                invested = (
                    quantity
                    * purchase_price
                )

                value = (
                    quantity
                    * current_price
                )

                pnl = value - invested

                file.write(
                    f"{symbol} | "
                    f"Quantity: {quantity} | "
                    f"Buy Price: ${purchase_price:.2f} | "
                    f"Current Price: ${current_price:.2f} | "
                    f"Value: ${value:.2f} | "
                    f"P/L: ${pnl:.2f}\n"
                )

            file.write(
                "\n" + "=" * 70 + "\n"
            )

            file.write(
                f"Total Invested: "
                f"${total_invested():.2f}\n"
            )

            file.write(
                f"Current Value: "
                f"${total_market_value():.2f}\n"
            )

            file.write(
                f"Total P/L: "
                f"${total_profit_loss():.2f}\n"
            )

        messagebox.showinfo(
            "Portfolio Saved",
            "Portfolio saved successfully!\n\n"
            "File: portfolio.txt"
        )

    except OSError as error:

        messagebox.showerror(
            "Save Error",
            f"Could not save portfolio.\n\n{error}"
        )


# ============================================================
# SIDEBAR NAVIGATION
# ============================================================

create_sidebar_button(
    "▣   Dashboard",
    dashboard
)

create_sidebar_button(
    "▤   My Portfolio",
    portfolio_page
)

create_sidebar_button(
    "◉   Market Watch",
    markets_page
)

create_sidebar_button(
    "◈   Analytics",
    analytics_page
)


# Separator

ctk.CTkFrame(
    sidebar,
    height=2,
    fg_color=BORDER
).pack(
    fill="x",
    padx=20,
    pady=25
)


create_sidebar_button(
    "💾   Save Portfolio",
    save_portfolio
)


def show_about():

    messagebox.showinfo(
        "About StockPulse",
        "StockPulse\n\n"
        "Professional Stock Portfolio Tracker\n"
        "CodeAlpha Internship - Task 2\n\n"
        "Built with Python, CustomTkinter "
        "and Matplotlib."
    )


create_sidebar_button(
    "ⓘ   About",
    show_about
)


# ============================================================
# START APPLICATION
# ============================================================

dashboard()

app.mainloop()