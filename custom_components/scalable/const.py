"""Constants for the Scalable Capital integration."""

DOMAIN = "scalable"

# Scalable has no published API. What it offers to software other than its own
# apps is the MCP server that AI assistants connect to, and that is what this
# integration talks to - see api.py.
MCP_URL = "https://mcp.scalable.capital/mcp"
# RFC 8707: the token is asked for this resource, and only this one.
RESOURCE = MCP_URL
AUTHORIZE_URL = "https://mcp.scalable.capital/authorize"
TOKEN_URL = "https://mcp.scalable.capital/token"
REGISTER_URL = "https://mcp.scalable.capital/register"

# Scalable registers a client without a secret only as a native app, and a
# native app only with a loopback address that names its port: an https address,
# my.home-assistant.io included, is refused ("Native clients may only register
# configured loopback redirect URIs"), and so is 127.0.0.1 without a port.
# Nothing listens there. The browser shows a page that does not load, and the
# address in its address bar is pasted back into the setup - see config_flow.py.
# The port is an arbitrary high one, so that nothing on the user's computer
# answers in its place.
REDIRECT_URI = "http://127.0.0.1:47861/scalable"
SCOPE = "openid profile offline_access"
# What Scalable shows on its consent screen and in its list of connections.
CLIENT_NAME = "Home Assistant"

# What an entry is called when the user does not name it: the title, the start of
# every entity id, the broker device.
DEFAULT_NAME = "Scalable"

CONF_CLIENT_ID = "client_id"
CONF_PORTFOLIO_ID = "portfolio_id"
CONF_REDIRECT_URL = "redirect_url"
CONF_REGISTER_AGAIN = "register_again"

CONF_SCAN_INTERVAL = "scan_interval"
# Minutes between two updates, unless the entry's options say otherwise.
DEFAULT_SCAN_INTERVAL = 15
MIN_SCAN_INTERVAL = 5
MAX_SCAN_INTERVAL = 1440

# Whether what Scalable no longer lists - a sold position, an entry taken off
# the watchlist, a deleted price alert - is taken out of Home Assistant too.
# Off unless asked for: removing a device takes its history with it.
CONF_REMOVE_STALE = "remove_stale"
# Overnight account ids typed in by hand, comma-separated: for the accounts
# Scalable picks past without naming them - see coordinator._async_overnights.
CONF_OVERNIGHT_ACCOUNTS = "overnight_accounts"

# Sent when an entry has finished setting up, with its id and its coordinator.
# A card's subscription hangs on a coordinator, and a reload - saving the
# options is one - replaces that coordinator with a new one.
SIGNAL_ENTRY_LOADED = "scalable_entry_loaded"

# The only tools this integration ever calls - eleven, all of them reading.
# Scalable's grant covers every tool its server has, trading included - the
# account's access level in Scalable is what narrows it - so on this side what
# keeps the integration to reading is this list, checked against the server's
# own annotations before any of them is used. See api.py.
TOOL_PORTFOLIOS = "list_accessible_portfolios"
TOOL_OVERVIEW = "get_portfolio_overview"
TOOL_HOLDINGS = "get_portfolio_holdings"
TOOL_QUOTE = "get_security_quote"
TOOL_CASH = "get_portfolio_cash_breakdown"
TOOL_WATCHLIST = "list_watchlist_items"
TOOL_TRANSACTIONS = "list_portfolio_transactions"
TOOL_ALERTS = "list_price_alerts"
# The three the dashboard card adds: a security's price over a period, what
# an order's detail page says, and the savings plans.
TOOL_CHART = "get_security_chart"
TOOL_TRANSACTION = "get_transaction_details"
TOOL_SAVINGS_PLANS = "list_savings_plans"
# The savings products beside the broker: the overnight account with its
# transactions, and the fixed-term accounts with their details.
TOOL_OVERNIGHT = "get_overnight_summary"
TOOL_OVERNIGHT_TRANSACTIONS = "list_overnight_transactions"
TOOL_FIXED_TERMS = "list_fixed_term_accounts"
TOOL_FIXED_TERM = "get_fixed_term_account"
# The portfolio groups the user made in Scalable's app - "Meine Aktien",
# "Meine ETFs" - with their valuation and their holdings, for the card.
TOOL_GROUPS = "list_portfolio_groups"
# Who is signed in: the first name the overnight account is labelled with,
# the way Scalable's app labels it.
TOOL_PROFILE = "get_account_profile"
# Scalable's "Market Insights": an AI summary of the news about one security
# and the headlines it was made from, in English or German only.
TOOL_NEWS = "get_security_news"
# Scalable Wealth, the managed portfolios beside the broker: which there are,
# and what each is worth and has made. No holdings and no history are offered.
TOOL_WEALTH_PORTFOLIOS = "list_wealth_portfolios"
TOOL_WEALTH = "get_wealth_overview"
NEWS_LOCALES = ("en_US", "de_DE")
# The summary changes about once a day; an hour between two readings of the
# same security keeps a dashboard that is opened often cheap.
NEWS_KEEP = 3600
READ_TOOLS = frozenset(
    {
        TOOL_GROUPS,
        TOOL_PROFILE,
        TOOL_OVERNIGHT,
        TOOL_OVERNIGHT_TRANSACTIONS,
        TOOL_FIXED_TERMS,
        TOOL_FIXED_TERM,
        TOOL_PORTFOLIOS,
        TOOL_OVERVIEW,
        TOOL_HOLDINGS,
        TOOL_QUOTE,
        TOOL_CASH,
        TOOL_WATCHLIST,
        TOOL_TRANSACTIONS,
        TOOL_ALERTS,
        TOOL_CHART,
        TOOL_TRANSACTION,
        TOOL_SAVINGS_PLANS,
        TOOL_NEWS,
        TOOL_WEALTH_PORTFOLIOS,
        TOOL_WEALTH,
    }
)

# The periods Scalable reports a performance for, shortest first. INTRADAY is the
# last trading day against the close before it - on a weekend or a holiday it
# still describes that day, and so does TWO_DAYS.
TIMEFRAMES = (
    "INTRADAY",
    "TWO_DAYS",
    "ONE_WEEK",
    "ONE_MONTH",
    "THREE_MONTHS",
    "SIX_MONTHS",
    "YEAR_TO_DATE",
    "ONE_YEAR",
    "MAX",
)

# Transaction statuses, as Scalable names them. An order that has run adds to or
# takes from a position; one that is still open is what the web app marks with a
# small clock beside the position.
TX_DONE = frozenset({"FILLED", "SETTLED"})
# CREATED is a status too, but Scalable's server answers "upstream_unavailable"
# as soon as the filter names it - measured, with every other combination fine.
TX_OPEN = ("REQUESTED", "PENDING", "PARTIAL_FILLED", "CANCEL_REQUESTED")

# The periods a price chart can be asked for, as Scalable's chart tool names
# them, and how many seconds an answer is kept: the card asks again on every
# look, and a year's curve does not change within the hour.
CHART_TIMEFRAMES = {
    "one_day": 300,
    "seven_days": 1800,
    "one_month": 3600,
    "three_months": 3 * 3600,
    "six_months": 6 * 3600,
    "year_to_date": 6 * 3600,
    "one_year": 6 * 3600,
    "max": 12 * 3600,
}
