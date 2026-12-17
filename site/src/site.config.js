// What makes this site the site of one integration. The layouts, the
// stylesheet and the pages' routes are the same in every repository; a new
// integration changes this file, the language files and the content folder.
export const SITE = {
  name: "Scalable Capital",
  domain: "scalable",
  repo: "https://github.com/somansch/scalable",
  marketplace:
    "https://my.home-assistant.io/redirect/marketplace_repository/?owner=somansch&repository=scalable&category=Integration",
  coffee: "https://buymeacoffee.com/ou4lgpvlju",
  // The page with all of somansch's integrations.
  hub: "https://somansch.github.io/",
  // The landing page's live demo. false: a site without one.
  demo: true,
};

// The documentation's side bar: fixed groups, in this order. A group
// without pages is not shown. Each entry is a file of that name in
// src/content/docs/<language>/; "overview" is the documentation's first page.
export const SIDEBAR = [
  { group: "start", pages: ["overview", "scalable-mcp", "installation", "setup"] },
  { group: "features", pages: ["options", "history-import", "reading-only", "logos"] },
  { group: "entities", pages: ["entities"] },
  { group: "automations", pages: ["automations"] },
  { group: "card", pages: ["card", "card-pages", "card-editor", "ticker-card", "ticker-card-editor"] },
  { group: "help", pages: ["good-to-know", "help"] },
];
