import { defineConfig } from "astro/config";

export default defineConfig({
  site: "https://www.soohyunglab.kr",
  trailingSlash: "ignore",
  build: { format: "directory" },
});
