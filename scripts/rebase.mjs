// Prefix root-absolute links in dist/ with BASE_PATH (e.g. /soohyung_homepage) so the
// github.io project URL works. Not needed once the custom domain serves the site at "/".
import { readdirSync, readFileSync, writeFileSync } from "node:fs";
import { join } from "node:path";

const base = (process.env.BASE_PATH || "").replace(/\/+$/, "");
if (!base) { console.log("rebase: no BASE_PATH, nothing to do"); process.exit(0); }
let n = 0;
for (const f of readdirSync("dist", { recursive: true })) {
  if (!/\.(html|css)$/.test(f)) continue;
  const p = join("dist", f);
  const s = readFileSync(p, "utf8");
  const fix = (u) => (u.startsWith(base + "/") ? u : base + u);
  const t = s
    .replace(/\b(href|src|poster|content)="(\/(?!\/)[^"]*)"/g, (_, a, u) => `${a}="${fix(u)}"`)
    .replace(/url\((["']?)(\/(?!\/)[^)"']*)/g, (_, q, u) => `url(${q}${fix(u)}`);
  if (t !== s) { writeFileSync(p, t); n++; }
}
console.log(`rebase: ${n} files -> ${base}`);
