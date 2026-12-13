// Wires the page to the two cards: each card's own editor writes its
// settings, the account tab writes what the made-up account holds, the
// cards redraw, and the YAML shows what the dashboard would store.
import { defineElements, createBackend, setIconsUrl } from "./hass.js";
import { buildAccount, newsFor, ACCOUNT_DEFAULTS } from "./portfolio.js";

const TAGS = { card: "scalable-card", ticker: "scalable-ticker-card" };
const $ = (selector, root = document) => root.querySelector(selector);
const $$ = (selector, root = document) => [...root.querySelectorAll(selector)];

// The page's words for this language, and the language Home Assistant
// speaks - the page's own to begin with.
const TEXT = JSON.parse($("#i18n").textContent);
let haLanguage = document.documentElement.lang || "en";

const account = { ...ACCOUNT_DEFAULTS };
let state = buildAccount(account);
// As the editors hand them over: changes only.
const configs = { card: { type: `custom:${TAGS.card}` }, ticker: { type: `custom:${TAGS.ticker}` } };
const elements = {};
const editors = {};
let editing = "card";

const backend = createBackend({ source: () => state, news: newsFor, onRefresh: () => refresh() });

function refresh() {
  state = buildAccount(account);
  const hass = backend.hass();
  for (const element of Object.values(elements)) element.hass = hass;
  backend.push();
}

// ------------------------------------------------------------ the settings

function applyConfig(which, next, fromEditor) {
  configs[which] = { type: `custom:${TAGS[which]}`, ...next };
  if (elements[which]) elements[which].setConfig(configs[which]);
  // Home Assistant hands every change back to the editor; so does the page.
  if (editors[which] && !fromEditor) editors[which].setConfig(configs[which]);
  if (which === editing) $("#yaml").textContent = toYaml(configs[which]);
}

function yamlValue(value, indent) {
  if (Array.isArray(value)) {
    if (!value.length) return " []";
    return value.map((item) => `\n${indent}- ${yamlScalar(item)}`).join("");
  }
  if (value && typeof value === "object") {
    return Object.entries(value)
      .map(([key, item]) => `\n${indent}${key}:${yamlValue(item, `${indent}  `)}`)
      .join("");
  }
  return ` ${yamlScalar(value)}`;
}

function yamlScalar(value) {
  if (typeof value !== "string") return String(value);
  const plain = /^[A-Za-z_/][\w ./:-]*$/.test(value) && !/^(true|false|null|yes|no|on|off)$/i.test(value) && !/: |\s$/.test(value);
  return plain ? value : JSON.stringify(value);
}

function toYaml(value) {
  return Object.entries(value)
    .filter(([, item]) => item !== undefined)
    .map(([key, item]) => `${key}:${yamlValue(item, "  ")}`)
    .join("\n");
}

// ------------------------------------------------------------ the editors

async function mountEditor(which) {
  const mount = $("[data-editor]");
  const Card = customElements.get(TAGS[which]);
  if (!mount || !Card.getConfigElement) return;
  // An editor writes its words once, when it is built - in Home Assistant
  // it is built anew every time the dialog opens. A new language builds a
  // new one here, open where the old one was.
  const before = editors[which];
  const editor = await Card.getConfigElement();
  if (before) {
    editor._openSuper = before._openSuper;
    editor._activeTabs = before._activeTabs;
  }
  // In Home Assistant an upload goes to its image store. Here the picture
  // stays in the browser.
  editor._uploadBackground = (setImage) => {
    const input = document.createElement("input");
    input.type = "file";
    input.accept = "image/*";
    input.addEventListener("change", () => {
      const file = input.files && input.files[0];
      if (file) setImage(URL.createObjectURL(file));
    });
    input.click();
  };
  editor.hass = backend.hass();
  editor.setConfig(configs[which]);
  editor.addEventListener("config-changed", (event) => {
    event.stopPropagation();
    applyConfig(which, event.detail.config, true);
    editor.setConfig(configs[which]);
  });
  editors[which] = editor;
  if (which === editing) mount.replaceChildren(editor);
}

function showEditor(which) {
  editing = which;
  for (const input of $$("[data-edit]")) input.checked = input.value === which;
  if (editors[which]) $("[data-editor]").replaceChildren(editors[which]);
  $("#yaml").textContent = toYaml(configs[which]);
}

// ------------------------------------------------------------ the account

function syncAccount() {
  for (const input of $$("[data-account]")) {
    const key = input.dataset.account;
    if (input.type === "radio") input.checked = input.value === String(account[key]);
    else if (input.type === "checkbox") input.checked = !!account[key];
    else input.value = account[key];
  }
  const market = new Intl.NumberFormat(document.documentElement.lang, {
    minimumFractionDigits: 1,
    maximumFractionDigits: 1,
    signDisplay: "exceptZero",
  }).format(account.market);
  $('[data-account-output="market"]').textContent = `${market} %`;
  $("#scenario-hint").textContent = TEXT.hints[account.scenario] || "";
}

// ------------------------------------------------------------ the page

async function start() {
  backend.setLanguage(haLanguage);
  const base = document.documentElement.dataset.base;
  setIconsUrl(`${base}card/mdi-all.json`);
  defineElements();
  await import(/* @vite-ignore */ `${base}card/scalable-card.js`);
  await Promise.all(Object.values(TAGS).map((tag) => customElements.whenDefined(tag)));

  for (const mount of $$("[data-card]")) {
    const which = mount.dataset.card;
    const element = document.createElement(TAGS[which]);
    element.setConfig(configs[which]);
    element.hass = backend.hass();
    mount.replaceChildren(element);
    elements[which] = element;
  }
  await mountEditor("card");
  await mountEditor("ticker");

  document.addEventListener("input", (event) => {
    const input = event.target;
    if (!input.dataset) return;
    if ("edit" in input.dataset) {
      if (input.checked) showEditor(input.value);
      return;
    }
    if (!input.dataset.account) return;
    if (input.type === "radio" && !input.checked) return;
    const key = input.dataset.account;
    account[key] = input.type === "range" ? Number(input.value) : input.type === "checkbox" ? input.checked : input.value;
    syncAccount();
    refresh();
  });

  document.addEventListener("click", (event) => {
    const button = event.target.closest("button");
    if (!button) return;
    if (button.dataset.tab) {
      $$("[data-tab]").forEach((item) => item.setAttribute("aria-selected", String(item === button)));
      $$("[data-panel]").forEach((panel) => (panel.hidden = panel.dataset.panel !== button.dataset.tab));
    } else if (button.id === "reset") {
      applyConfig(editing, {});
    } else if (button.id === "copy") {
      const done = () => {
        button.textContent = TEXT.copied;
        setTimeout(() => (button.textContent = TEXT.copy), 1600);
      };
      navigator.clipboard.writeText($("#yaml").textContent).then(done, () => {
        const range = document.createRange();
        range.selectNodeContents($("#yaml"));
        getSelection().removeAllRanges();
        getSelection().addRange(range);
      });
    }
  });

  // The cards read light and dark from the page.
  document.addEventListener("themechange", () => {
    refresh();
    for (const editor of Object.values(editors)) editor.hass = backend.hass();
  });

  $("#language").addEventListener("change", async (event) => {
    haLanguage = event.target.value;
    backend.setLanguage(haLanguage);
    refresh();
    await mountEditor("card");
    await mountEditor("ticker");
  });

  syncAccount();
  showEditor("card");
  document.documentElement.classList.add("is-ready");
}

start();
