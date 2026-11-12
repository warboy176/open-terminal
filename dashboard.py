"""open-terminal dashboard: one screen, three panels, refreshes itself.

Stocks and crypto are DataTables so the columns line up; headlines are a plain list. Data is
fetched off the UI thread by Textual's worker, so a slow feed never freezes the screen.
"""
from textual.app import App, ComposeResult
from textual.containers import Horizontal, Vertical
from textual.widgets import DataTable, Footer, Header, Static
from textual import work

from config import CRYPTOS, HEADLINES, REFRESH_SECONDS, STOCKS
from data_fetcher import fetch_crypto_data, fetch_headlines, fetch_stock_data


def _money(v):
    try:
        v = float(v)
    except (TypeError, ValueError):
        return "-"
    return f"{v:,.2f}" if v >= 1 else f"{v:,.4f}"


def _pct(v):
    try:
        v = float(v)
    except (TypeError, ValueError):
        return "-"
    colour = "green" if v >= 0 else "red"
    return f"[{colour}]{v:+.2f}%[/{colour}]"


class MarketTerminal(App):
    CSS = """
    Screen { layout: vertical; }
    #markets { height: 1fr; }
    .panel { width: 1fr; border: round $accent; }
    #news { height: 1fr; border: round $accent; padding: 0 1; }
    .title { text-style: bold; padding: 0 1; }
    """
    BINDINGS = [("r", "refresh", "Refresh now"), ("q", "quit", "Quit")]
    TITLE = "open-terminal"
    SUB_TITLE = "free market terminal - analysis only, not advice"

    def compose(self) -> ComposeResult:
        yield Header()
        with Horizontal(id="markets"):
            with Vertical(classes="panel"):
                yield Static("Stocks", classes="title")
                yield DataTable(id="stocks", zebra_stripes=True)
            with Vertical(classes="panel"):
                yield Static("Crypto", classes="title")
                yield DataTable(id="crypto", zebra_stripes=True)
        yield Static("Loading headlines...", id="news")
        yield Footer()

    def on_mount(self) -> None:
        for tid in ("stocks", "crypto"):
            self.query_one(f"#{tid}", DataTable).add_columns("Symbol", "Price", "Change", "Day")
        self.action_refresh()
        self.set_interval(REFRESH_SECONDS, self.action_refresh)

    def action_refresh(self) -> None:
        self.load_data()

    @work(exclusive=True)
    async def load_data(self) -> None:
        stocks = await fetch_stock_data(STOCKS)
        crypto = await fetch_crypto_data(CRYPTOS)
        news = await fetch_headlines(HEADLINES)
        self._fill("stocks", stocks)
        self._fill("crypto", crypto)
        lines = []
        for h in news[:16]:
            title = h.get("title") if isinstance(h, dict) else str(h)
            src = ""
            if isinstance(h, dict):
                src = h.get("source") or ""
                if not src and "//" in (h.get("link") or ""):
                    src = h["link"].split("/")[2].replace("www.", "")
            lines.append(f"- {title}" + (f"  [dim]({src})[/dim]" if src else ""))
        self.query_one("#news", Static).update("\n".join(lines) or "No headlines returned.")

    def _fill(self, table_id: str, data: dict) -> None:
        table = self.query_one(f"#{table_id}", DataTable)
        table.clear()
        for sym, row in data.items():
            if not isinstance(row, dict) or row.get("error"):
                table.add_row(sym, "-", "-", "[red]unavailable[/red]")
                continue
            day = f"{_money(row.get('low'))} - {_money(row.get('high'))}"
            table.add_row(sym, _money(row.get("price")), _pct(row.get("change_percent")), day)
