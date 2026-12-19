import { defineConfig } from "astro/config";

export default defineConfig({
  site: "https://www.soohyunglab.kr",
  trailingSlash: "ignore",
  build: { format: "directory" },
  // Addresses of the old Google Sites homepage.
  redirects: { "/home": "/", "/dr-soohyung-park": "/prof-soohyung-park/" },
});
