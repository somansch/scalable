import { defineConfig } from "astro/config";

// GitHub Pages serves a project site below /<repository>/.
export default defineConfig({
  site: "https://somansch.github.io",
  base: "/scalable",
  trailingSlash: "always",
  // Astro's own toolbar of the development server; never part of the built site.
  devToolbar: { enabled: false },
  // English at the root, every other language below its code.
  i18n: {
    defaultLocale: "en",
    locales: ["en", "de", "fr", "it", "es", "nl"],
    routing: { prefixDefaultLocale: false },
  },
});
