// A made-up broker account, in the shape the integration hands the cards:
// positions, a watchlist, price alerts, savings plans, transactions, an
// overnight account, a fixed-term deposit and a credit line - with price
// curves that end on the present moment. Every company here is invented.

export const SCENARIOS = ["ok", "sign_in"];
export const ACCOUNT_DEFAULTS = { scenario: "ok", market: 0.4, overnight: true, fixed: true, credit: true, wealth: true };

const ZONE = "Europe/Berlin";
const DAY = 86400000;
const OPEN = 6;
const CLOSE = 23;

// ------------------------------------------------------------ the clock

const clock = new Intl.DateTimeFormat("en-GB", {
  timeZone: ZONE,
  hourCycle: "h23",
  year: "numeric",
  month: "2-digit",
  day: "2-digit",
  hour: "2-digit",
  minute: "2-digit",
  weekday: "short",
});

// A moment as Scalable's clock in Germany reads it.
function berlin(ms) {
  const parts = {};
  for (const part of clock.formatToParts(new Date(ms))) parts[part.type] = part.value;
  return {
    y: Number(parts.year),
    m: Number(parts.month),
    d: Number(parts.day),
    h: Number(parts.hour),
    min: Number(parts.minute),
    weekend: parts.weekday === "Sat" || parts.weekday === "Sun",
  };
}

// A time on Germany's clock as a moment.
function moment(y, m, d, h, min = 0) {
  const guess = Date.UTC(y, m - 1, d, h, min);
  const read = berlin(guess);
  return guess - (Date.UTC(read.y, read.m - 1, read.d, read.h, read.min) - guess);
}

// The trading days up to the present one, oldest first, and the moment the
// charts end on: now inside trading hours, else the last close.
function calendar(count) {
  const now = Date.now();
  let at = berlin(now);
  let end = now;
  let noon = moment(at.y, at.m, at.d, 12);
  if (at.weekend || at.h < OPEN) {
    do {
      noon -= DAY;
      at = berlin(noon);
    } while (at.weekend);
    end = moment(at.y, at.m, at.d, CLOSE);
  } else if (at.h >= CLOSE) {
    end = moment(at.y, at.m, at.d, CLOSE);
  }
  const days = [];
  for (let cursor = noon; days.length < count; cursor -= DAY) {
    const day = berlin(cursor);
    if (!day.weekend) days.unshift({ y: day.y, m: day.m, d: day.d });
  }
  return { days, end };
}

// ------------------------------------------------------------ the securities

const svg = (body, color) =>
  `data:image/svg+xml,${encodeURIComponent(
    `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="${color}"/>${body}</svg>`,
  )}`;
const W = 'fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"';

// name, short name, kind, units held, yesterday's close, average price paid,
// the day's own move, yearly drift and daily swing of its curve, its mark.
const SECURITIES = [
  ["DE000DEMO011", "Nordwind Energie", "NWE", "STOCK", 40, 86.9, 61.3, 0.006, 0.34, 0.016, svg(`<path ${W} d="M32 34V54M32 34 18 14M32 34l20-8M32 34 22 50"/>`, "#0f6e8c")],
  ["US000DEMO029", "Helix Robotics", "HLXR", "STOCK", 12, 409.6, 356.1, 0.011, 0.22, 0.019, svg(`<path ${W} d="M20 12c0 14 24 12 24 20S20 38 20 52M44 12c0 14-24 12-24 20s24 6 24 20"/>`, "#5b3fd1")],
  ["DE000DEMO037", "Alpenquell Getränke", "AQG", "STOCK", 55, 34.3, 38.9, -0.009, -0.11, 0.011, svg(`<path ${W} d="M10 46 24 24l8 10 8-16 14 28z"/>`, "#2a8f5c")],
  ["US000DEMO045", "Meridian Pharma", "MRDN", "STOCK", 18, 155.1, 129.75, 0.003, 0.17, 0.013, svg(`<circle ${W} cx="32" cy="32" r="18"/><path ${W} d="M32 14v36"/>`, "#c2410c")],
  ["IE000DEMO052", "Globus World Equity (Acc)", "GWEQ", "ETF", 210, 96.2, 84.2, 0.002, 0.13, 0.008, svg(`<circle ${W} cx="32" cy="32" r="19"/><path ${W} d="M13 32h38M32 13c-10 10-10 28 0 38M32 13c10 10 10 28 0 38"/>`, "#1d4ed8")],
  ["IE000DEMO060", "Globus Emerging Markets (Dist)", "GEMD", "ETF", 320, 31.0, 29.4, -0.001, 0.07, 0.01, svg(`<circle ${W} cx="32" cy="32" r="19"/><path ${W} d="M20 38l8-8 6 6 10-12"/>`, "#0e7490")],
  ["IE000DEMO078", "Terra Clean Energy (Acc)", "TCLN", "ETF", 150, 12.9, 14.1, -0.006, -0.09, 0.015, svg(`<path ${W} d="M34 10 18 36h14l-4 18 18-28H32z"/>`, "#4d7c0f")],
  ["US000DEMO086", "Polaris Semiconductors", "PLRS", "STOCK", 0, 264.8, 0, 0.014, 0.41, 0.022, svg(`<path ${W} d="M32 10v44M10 32h44M17 17l30 30M47 17 17 47"/>`, "#111827")],
  ["DE000DEMO094", "Baltic Shipping", "BLTS", "STOCK", 0, 19.95, 0, -0.007, 0.04, 0.014, svg(`<path ${W} d="M10 40h44l-6 12H16zM32 12v28M32 16l14 20H32"/>`, "#1e3a8a")],
  ["US000DEMO102", "Orion Aerospace", "ORAS", "STOCK", 0, 143.2, 0, 0.003, 0.19, 0.015, svg(`<circle cx="20" cy="40" r="4" fill="#fff"/><circle cx="32" cy="24" r="4" fill="#fff"/><circle cx="46" cy="34" r="4" fill="#fff"/><path ${W} stroke-width="2.5" d="M20 40 32 24l14 10"/>`, "#7c2d12")],
].map(([isin, name, symbol, type, quantity, close, average, move, drift, swing, logo]) => ({
  isin, name, symbol, type, quantity, close, average, move, drift, swing, logo,
}));

const PLANS = { IE000DEMO052: [150, "MONTHLY", 3], IE000DEMO060: [50, "MONTHLY", 0], US000DEMO045: [75, "QUARTERLY", 0] };
const CASH = 2418.63;
const CRYPTO = 356.2;
const DEPOSIT = { amount: 1000, daysAgo: 16 }; // trading days

// The same "random" numbers on every visit.
function noise(seed) {
  let state = 0;
  for (let i = 0; i < seed.length; i += 1) state = (state * 31 + seed.charCodeAt(i)) >>> 0;
  return () => {
    state = (state + 0x6d2b79f5) >>> 0;
    let t = state;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296 - 0.5;
  };
}

const round = (value, digits = 2) => Math.round(value * 10 ** digits) / 10 ** digits;
const iso = (ms) => new Date(ms).toISOString();

// Daily closes up to yesterday's, walked back from it.
function closes(security, count) {
  const random = noise(security.isin);
  const out = new Array(count);
  out[count - 1] = security.close;
  for (let i = count - 1; i > 0; i -= 1) {
    const change = security.drift / 252 + security.swing * (random() + random());
    out[i - 1] = out[i] / (1 + change);
  }
  return out;
}

// The way from one close to the next figure, in steps: mostly straight,
// with a wobble that is gone at both ends.
function path(from, to, steps, seed, swing) {
  const random = noise(seed);
  const out = [];
  let wobble = 0;
  for (let k = 1; k <= steps; k += 1) {
    wobble = wobble * 0.86 + random() * swing * from * 0.35;
    const share = k / steps;
    out.push(from + (to - from) * share + wobble * Math.sin(Math.PI * share));
  }
  out[out.length - 1] = to;
  return out;
}

const COUNT = 330; // trading days of history, about fifteen months

// ------------------------------------------------------------ the account

export function buildAccount(account) {
  const { days, end } = calendar(COUNT);
  const today = days[COUNT - 1];
  const dayOpen = (day) => moment(day.y, day.m, day.d, OPEN);
  const dayClose = (day) => moment(day.y, day.m, day.d, CLOSE);
  const market = account.market / 100;
  const firstOfYear = days.findIndex((day) => day.y === today.y);

  // How far back each of Scalable's periods reaches, as the index of the
  // close it is measured against.
  const back = {
    INTRADAY: COUNT - 2,
    TWO_DAYS: COUNT - 3,
    ONE_WEEK: COUNT - 7,
    ONE_MONTH: COUNT - 23,
    THREE_MONTHS: COUNT - 65,
    SIX_MONTHS: COUNT - 128,
    YEAR_TO_DATE: Math.max(0, firstOfYear - 1),
    ONE_YEAR: COUNT - 254,
    MAX: 0,
  };

  const book = SECURITIES.map((security) => {
    const history = closes(security, COUNT - 1); // index i: close of days[i]
    const price = round(security.close * (1 + security.move + market), security.close < 50 ? 3 : 2);
    const performance = {};
    for (const [frame, index] of Object.entries(back)) {
      performance[frame] = { fraction: price / history[index] - 1, per_unit: round(price - history[index], 4) };
    }
    return { ...security, history, price, performance };
  });
  const byIsin = Object.fromEntries(book.map((item) => [item.isin, item]));

  const quote = (item) => ({
    price: item.price,
    bid: round(item.price * 0.9994, 3),
    ask: round(item.price * 1.0006, 3),
    currency: "EUR",
    time: iso(end),
    outdated: false,
    performance: item.performance,
  });

  const held = book.filter((item) => item.quantity > 0);
  const positions = held.map((item) => {
    const value = round(item.quantity * item.price);
    const invested = round(item.quantity * item.average);
    const plan = PLANS[item.isin];
    return {
      isin: item.isin,
      name: item.name,
      type: item.type,
      quantity: item.quantity,
      value,
      invested,
      average_price: item.average,
      gain: round(value - invested),
      gain_fraction: value / invested - 1,
      savings_plan: plan ? { amount: plan[0], frequency: plan[1] } : null,
      ...quote(item),
    };
  });
  const watchlist = book
    .filter((item) => item.quantity === 0)
    .map((item) => ({ isin: item.isin, name: item.name, type: item.type, ...quote(item) }));

  const securities = round(positions.reduce((sum, item) => sum + item.value, 0));
  const total = round(securities + CRYPTO + CASH);

  // What the whole account was worth at each close: the units of today at
  // the prices of then, less what was paid in since.
  const depositDay = COUNT - 1 - DEPOSIT.daysAgo;
  const worth = [];
  for (let i = 0; i < COUNT - 1; i += 1) {
    const then = held.reduce((sum, item) => sum + item.quantity * item.history[i], 0);
    worth.push(then + CRYPTO + CASH - (i < depositDay ? DEPOSIT.amount : 0));
  }
  worth.push(total);
  const returns = {};
  for (const [frame, index] of Object.entries(back)) {
    returns[frame] = round(total - worth[index] - (index < depositDay ? DEPOSIT.amount : 0));
  }

  // -------------------------------------------------------- transactions

  const at = (daysAgo, hour, minute = 0) => {
    const day = days[COUNT - 1 - daysAgo];
    return iso(Math.min(end, moment(day.y, day.m, day.d, hour, minute)));
  };
  const trade = (id, daysAgo, hour, isin, side, quantity, price, more = {}) => ({
    id,
    kind: "security",
    category: "SECURITY_TRANSACTION",
    status: "SETTLED",
    currency: "EUR",
    isCancellation: false,
    lastEventAt: at(daysAgo, hour, 12),
    description: byIsin[isin].name,
    security: {
      isin,
      transactionType: "SINGLE",
      quantity: String(quantity),
      amount: String(round((side === "BUY" ? -1 : 1) * quantity * price)),
      side,
      limitPrice: null,
      stopPrice: null,
    },
    cash: null,
    nonTradeSecurity: null,
    ...more,
  });
  const money = (id, daysAgo, type, amount, description = "", relatedIsin = null) => ({
    id,
    kind: "cash",
    category: "CASH_TRANSACTION",
    status: "SETTLED",
    currency: "EUR",
    isCancellation: false,
    lastEventAt: at(daysAgo, 6),
    description,
    security: null,
    cash: { relatedIsin, transactionType: type, amount: String(amount) },
    nonTradeSecurity: null,
  });
  const nordwind = byIsin.DE000DEMO011;
  const limit = round(nordwind.close * 1.06, 1);
  const open = trade("demo-open-1", 0, 8, "DE000DEMO011", "SELL", 15, limit, { status: "PENDING" });
  open.security.amount = "0";
  open.security.limitPrice = String(limit);
  const plan = (id, daysAgo, isin, amount) => {
    const item = byIsin[isin];
    const price = item.history[COUNT - 1 - daysAgo];
    const entry = trade(id, daysAgo, 9, isin, "BUY", round(amount / price, 4), price);
    entry.security.transactionType = "SAVINGS_PLAN";
    entry.security.amount = String(-amount);
    return entry;
  };
  const transactions = [
    open,
    plan("demo-plan-3", 3, "IE000DEMO052", 150),
    plan("demo-plan-4", 3, "IE000DEMO060", 50),
    money("demo-fee-1", 5, "FEE", -4.99, "Entgelt PRIME+ Broker"),
    trade("demo-buy-2", 8, 10, "US000DEMO029", "BUY", 4, byIsin.US000DEMO029.history[COUNT - 9]),
    money("demo-div-1", 11, "DISTRIBUTION", 38.4, "Globus Emerging Markets (Dist)", "IE000DEMO060"),
    money("demo-deposit-1", DEPOSIT.daysAgo, "DEPOSIT", DEPOSIT.amount),
    trade("demo-sell-1", 19, 15, "DE000DEMO037", "SELL", 20, byIsin.DE000DEMO037.history[COUNT - 20]),
    plan("demo-plan-1", 24, "IE000DEMO052", 150),
    plan("demo-plan-2", 24, "IE000DEMO060", 50),
    money("demo-fee-2", 26, "FEE", -4.99, "Entgelt PRIME+ Broker"),
    trade("demo-buy-1", 31, 11, "DE000DEMO011", "BUY", 10, byIsin.DE000DEMO011.history[COUNT - 32]),
  ];

  // The next run of a plan: the first of next month, or of the next quarter.
  const nextRun = (months) => {
    let month = today.m + 1;
    if (months === 3) month = Math.ceil(today.m / 3) * 3 + 1;
    const year = today.y + Math.floor((month - 1) / 12);
    return `${year}-${String(((month - 1) % 12) + 1).padStart(2, "0")}-01`;
  };
  const savingsPlans = Object.entries(PLANS).map(([isin, [amount, frequency, rate]]) => ({
    amount: String(amount),
    instrument: { name: byIsin[isin].name, identifier: isin },
    configuration: {
      frequency,
      nextExecutionDate: nextRun(frequency === "QUARTERLY" ? 3 : 1),
      dynamizationRate: rate ? String(rate) : null,
    },
  }));

  const polaris = byIsin.US000DEMO086;
  const alerts = [
    { id: "demo-alert-1", identifier: polaris.isin, name: polaris.name, type: "STOCK", price: round(polaris.close * 0.93, 0), direction: "BELOW", active: true, triggered: null },
    { id: "demo-alert-2", identifier: polaris.isin, name: polaris.name, type: "STOCK", price: round(polaris.close * 1.08, 0), direction: "ABOVE", active: true, triggered: null },
    { id: "demo-alert-3", identifier: nordwind.isin, name: nordwind.name, type: "STOCK", price: round(nordwind.close * 1.1, 0), direction: "ABOVE", active: true, triggered: null },
    { id: "demo-alert-4", identifier: nordwind.isin, name: nordwind.name, type: "STOCK", price: round(nordwind.close * 0.97, 0), direction: "ABOVE", active: false, triggered: at(6, 14, 37) },
  ];

  // -------------------------------------------------------- the other products

  // The first of a month, counted back from the present one.
  const firstOf = (monthsBack) => {
    const month = today.m - 1 - monthsBack;
    return iso(moment(today.y + Math.floor(month / 12), (((month % 12) + 12) % 12) + 1, 1, 0));
  };
  const payout = `${today.m === 12 ? today.y + 1 : today.y}-${String((today.m % 12) + 1).padStart(2, "0")}-01`;
  const overnight = {
    id: "demo-overnight",
    name: "Reserve",
    owner_kind: "personal",
    active: true,
    balance: 12500,
    interest_rate: 0.02,
    accrued: round((12500 * 0.02 * today.d) / 365),
    interest_bearing: 12500,
    lifetime_interest: 318.42,
    next_payout: round((12500 * 0.02 * 30) / 365),
    next_payout_date: `${payout}T00:00:00+00:00`,
    transactions: [
      { id: "demo-on-3", status: "SETTLED", isCancellation: false, lastEventAt: firstOf(0), description: "", cashTransactionType: "INTEREST", amount: "20.31" },
      { id: "demo-on-2", status: "SETTLED", isCancellation: false, lastEventAt: at(34, 6), description: "", cashTransactionType: "CASH_TRANSFER_IN", amount: "2500" },
      { id: "demo-on-1", status: "SETTLED", isCancellation: false, lastEventAt: firstOf(2), description: "", cashTransactionType: "INTEREST", amount: "16.88" },
    ],
  };
  const start = days[COUNT - 1 - 63];
  const startMs = moment(start.y, start.m, start.d, 0);
  const maturity = moment(start.m > 6 ? start.y + 1 : start.y, ((start.m + 5) % 12) + 1, Math.min(start.d, 28), 0);
  const fixed = {
    id: "demo-fixed",
    name: "Deposit 2027",
    state: "ACTIVE",
    amount: 5000,
    currency: "EUR",
    months: 6,
    nominal_rate: 0.0245,
    effective_rate: 0.0247,
    start: iso(startMs),
    maturity: iso(maturity),
    accrued: (5000 * 0.0245 * (end - startMs)) / (365 * DAY),
    payout: round(5000 + (5000 * 0.0245 * (maturity - startMs)) / (365 * DAY)),
    auto_renewal: false,
  };

  const signIn = account.scenario === "sign_in";
  const payload = {
    entry_id: "demo",
    name: "Scalable",
    ok: !signIn,
    sign_in_needed: signIn,
    // Waiting for a new sign-in, the figures are the last ones read.
    updated: iso(signIn ? Date.now() - 26 * 3600000 : Date.now() - 4 * 60000),
    valued: iso(end),
    total,
    securities,
    crypto: CRYPTO,
    cash: CASH,
    buying_power: account.credit ? round(CASH + 6800) : CASH,
    returns,
    positions,
    planned: [],
    watchlist,
    alerts,
    transactions,
    savings_plans: savingsPlans,
    overnights: account.overnight ? [overnight] : [],
    overnight: account.overnight ? overnight : null,
    fixed_terms: account.fixed ? [fixed] : [],
    groups: [],
    ungrouped: [],
    credit: account.credit ? { line: 10000, used: 3200, available: 6800 } : null,
    // A managed portfolio: Scalable says what it is worth and what it has made.
    wealth: account.wealth
      ? [
          {
            id: "demo-wealth",
            name: "Wealth Portfolio",
            value: 25000,
            return: 1250,
            return_rate: 0.0526,
            time_weighted_return: 0.0512,
            as_of: new Date(Date.now()).toISOString(),
          },
        ]
      : [],
    sensors: { total: "sensor.scalable_portfolio_total", securities: null, return: null, invested: null },
  };

  // -------------------------------------------------------- the curves

  const STEP = 10 * 60000;
  // One trading day of a figure in steps, from the close before it.
  const dayPath = (from, to, day, last, seed, swing) => {
    const first = dayOpen(day);
    const until = last ? end : dayClose(day);
    const steps = Math.max(1, Math.round((until - first) / STEP));
    return path(from, to, steps, seed, swing).map((value, k) => [first + (k + 1) * STEP > until ? until : first + (k + 1) * STEP, value]);
  };

  function chart(isin, timeframe) {
    const item = byIsin[isin];
    if (!item) return null;
    const closeOf = (i) => (i === COUNT - 1 ? item.price : item.history[i]);
    const stamp = (points) => points.map(([t, value]) => [iso(t), round(value, 4)]);
    if (timeframe === "one_day" || timeframe === "seven_days") {
      const first = timeframe === "one_day" ? COUNT - 2 : COUNT - 5;
      let points = [];
      for (let i = first; i < COUNT; i += 1) {
        const rows = dayPath(closeOf(i - 1), closeOf(i), days[i], i === COUNT - 1, `${isin}${i}`, item.swing);
        points = points.concat(timeframe === "one_day" ? rows : rows.filter((_, k) => k % 6 === 5 || k === rows.length - 1));
      }
      // One day: the day before in front, and the close between the two as
      // the reference the day is measured against.
      const reference = timeframe === "one_day" ? COUNT - 2 : first - 1;
      return { reference: round(closeOf(reference), 4), reference_time: iso(dayClose(days[reference])), points: stamp(points) };
    }
    const from = {
      one_month: back.ONE_MONTH,
      three_months: back.THREE_MONTHS,
      six_months: back.SIX_MONTHS,
      year_to_date: back.YEAR_TO_DATE,
      one_year: back.ONE_YEAR,
      max: 0,
    }[timeframe];
    if (from === undefined) return null;
    const points = [];
    for (let i = from + 1; i < COUNT - 1; i += 1) points.push([dayClose(days[i]), closeOf(i)]);
    points.push([end, item.price]);
    return { reference: round(closeOf(from), 4), reference_time: iso(dayClose(days[from])), points: stamp(points) };
  }

  // What Home Assistant has recorded for the account's value, as its
  // long-term statistics answer: one row per day, hour or five minutes.
  function statistics(period, startTime) {
    const from = new Date(startTime).getTime();
    const rows = [];
    for (let i = 1; i < COUNT; i += 1) {
      const day = days[i];
      if (dayClose(day) < from) continue;
      if (period === "day") {
        rows.push({ start: moment(day.y, day.m, day.d, 0), state: round(worth[i]) });
        continue;
      }
      const every = period === "hour" ? 6 : 1; // of ten-minute steps
      // A row is named by the start of its hour, or of its step, and holds
      // the value at its end, the way the recorder's rows do: the day's
      // first one starts at the opening.
      const open = dayOpen(day);
      dayPath(worth[i - 1], worth[i], day, i === COUNT - 1, `total${i}`, 0.006).forEach(([, value], k, all) => {
        if (k % every === every - 1 || k === all.length - 1) {
          rows.push({ start: open + (k - (k % every)) * STEP, state: round(value) });
        }
      });
    }
    return rows;
  }

  // One transaction's own page.
  function transaction(id) {
    const tx = transactions.find((item) => item.id === id);
    if (!tx) return null;
    const when = new Date(tx.lastEventAt).getTime();
    const pending = tx.status === "PENDING";
    const detail = { isPending: pending, documents: [], transactionReference: `DEMO-${id.slice(5).toUpperCase()}` };
    if (tx.security) {
      const quantity = Number(tx.security.quantity);
      const amount = Math.abs(Number(tx.security.amount));
      detail.security = { isin: tx.security.isin };
      detail.securityTrade = {
        numberOfShares: { total: String(quantity), filled: pending ? "0" : String(quantity) },
        limitPrice: tx.security.limitPrice,
        stopPrice: null,
        averagePrice: pending ? null : String(round(amount / quantity, 4)),
        totalAmount: pending ? null : String(amount),
        fee: pending || tx.security.transactionType === "SAVINGS_PLAN" ? null : "0.99",
        taxes: null,
        validUntil: pending ? iso(when + 90 * DAY) : null,
        tradingVenue: "SEIX",
      };
      detail.history = pending
        ? [{ state: "REQUESTED", timestamp: tx.lastEventAt, numberOfShares: { total: String(quantity) } }]
        : [
            { state: "REQUESTED", timestamp: iso(when - 4000), numberOfShares: { total: String(quantity) } },
            { state: "FILLED", timestamp: tx.lastEventAt, amount: String(amount) },
            { state: "SETTLED", timestamp: iso(when + 2 * DAY), amount: String(amount) },
          ];
      if (!pending) detail.documents = ["Securities settlement"];
    } else if (tx.cash) {
      detail.cash = { amount: tx.cash.amount, taxDetails: null };
      detail.history = [{ state: "SETTLED", timestamp: tx.lastEventAt, amount: String(Math.abs(Number(tx.cash.amount))) }];
    }
    return detail;
  }

  const marks = Object.fromEntries(book.map((item) => [item.isin, { symbol: item.symbol, logo: item.logo, retry: false }]));
  return { payload, chart, statistics, transaction, marks, end };
}

// Scalable's Market Insights, made up: a line, the whole text, the headlines.
const NEWS = {
  DE000DEMO011: {
    en: [
      "Nordwind Energie rises after winning a tender for an offshore wind farm in the Baltic Sea.",
      "Nordwind Energie rises after winning a tender for an offshore wind farm in the Baltic Sea. The company expects the project to add about a tenth to its installed capacity by the end of the decade. Analysts point to the full order book, but also to higher financing costs for projects of this size.",
      ["Nordwind wins Baltic Sea tender", "Wind builders report full order books", "Financing costs weigh on offshore projects"],
    ],
    de: [
      "Nordwind Energie steigt nach dem Zuschlag für einen Offshore-Windpark in der Ostsee.",
      "Nordwind Energie steigt nach dem Zuschlag für einen Offshore-Windpark in der Ostsee. Das Unternehmen rechnet damit, dass das Projekt die installierte Leistung bis zum Ende des Jahrzehnts um etwa ein Zehntel erhöht. Analysten verweisen auf die vollen Auftragsbücher, aber auch auf höhere Finanzierungskosten für Projekte dieser Größe.",
      ["Nordwind erhält Zuschlag in der Ostsee", "Windanlagenbauer melden volle Auftragsbücher", "Finanzierungskosten belasten Offshore-Projekte"],
    ],
  },
  US000DEMO086: {
    en: [
      "Polaris Semiconductors gains as demand for its power chips beats the company's own forecast.",
      "Polaris Semiconductors gains as demand for its power chips beats the company's own forecast. Management raised the outlook for the current quarter and named data centres as the main driver. Observers note that two large customers account for much of the growth.",
      ["Polaris raises its outlook", "Power chips in short supply", "Chip makers depend on few large customers"],
    ],
    de: [
      "Polaris Semiconductors legt zu, weil die Nachfrage nach Leistungschips die eigene Prognose übertrifft.",
      "Polaris Semiconductors legt zu, weil die Nachfrage nach Leistungschips die eigene Prognose übertrifft. Das Management hob den Ausblick für das laufende Quartal an und nannte Rechenzentren als wichtigsten Treiber. Beobachter merken an, dass zwei Großkunden einen großen Teil des Wachstums ausmachen.",
      ["Polaris hebt den Ausblick an", "Leistungschips bleiben knapp", "Chiphersteller hängen an wenigen Großkunden"],
    ],
  },
};

const SOURCES = ["Demo Wire", "Market Courier", "The Ledger"];

export function newsFor(isin, locale, end) {
  const item = NEWS[isin];
  if (!item) return null;
  const [short, long, headlines] = item[locale === "de_DE" ? "de" : "en"];
  return {
    short,
    long,
    updated: new Date(Date.now() - 5 * 3600000).toISOString(),
    sources: headlines.map((headline, i) => ({
      headline,
      source: SOURCES[i],
      time: new Date(Date.now() - (7 + i * 9) * 3600000).toISOString(),
    })),
  };
}
