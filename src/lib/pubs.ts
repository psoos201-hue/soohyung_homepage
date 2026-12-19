// Publication list: shared by the build (first view) and the browser (live update from the gist).
export const GIST = "https://gist.githubusercontent.com/psoos201-hue/db61ab940278318f04452b98233bc79a/raw/publications.json";
export type Article = { title: string; authors: string; journal: string; link: string; Corresponding_Author: string; "1st_author": string };
export type Year = { year: string; articles: Article[] };

// Download and check the gist. Returns null on any problem, so the caller keeps the list it has.
export async function load(ms: number): Promise<Year[] | null> {
  try {
    const r = await fetch(GIST, { cache: "no-cache", signal: AbortSignal.timeout(ms) });
    if (!r.ok) return null;
    const d = await r.json();
    const ok = Array.isArray(d) && d.length > 0 && d.every((y) => y.year && Array.isArray(y.articles) && y.articles.every((a: Article) => a.title && a.authors && a.journal));
    return ok ? d : null;
  } catch {
    return null;
  }
}

const esc = (s: unknown) => String(s ?? "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");

// Authors are written "S. Park, Y. Yi, …". Bold Soohyung Park only: if a paper has two "S. Park",
// it is listed here by the start of its title, with Soohyung's position (counted from 0).
const myIndex: Record<string, number> = { "Impact of gamma-ray irradiation on the electronic": 10 };
const authorsHtml = (a: Article) => {
  const names = a.authors.split(",").map((x) => x.trim());
  const special = Object.keys(myIndex).find((t) => a.title.startsWith(t));
  const me = special ? myIndex[special] : names.findIndex((x) => /^S\.? ?Park\*?$/.test(x));
  return names.map((x, i) => (i === me ? `<b>${esc(x)}</b>` : esc(x))).join(", ");
};

export const counts = (d: Year[]) => {
  const all = d.flatMap((y) => y.articles);
  return {
    total: all.length,
    first: all.filter((a) => a["1st_author"] === "Y").length,
    corr: all.filter((a) => a.Corresponding_Author === "Y").length,
  };
};

export const yearsHtml = (d: Year[], ko = false) =>
  `<button class="on" data-y="all">${ko ? "전체" : "All"}</button>` + d.map((y) => `<button data-y="${esc(y.year)}">${esc(y.year)}</button>`).join("");

export const listHtml = (d: Year[], ko = false) => {
  let n = counts(d).total + 1;
  const item = (a: Article) => {
    n -= 1;
    const f = a["1st_author"] === "Y", c = a.Corresponding_Author === "Y";
    const title = /^https?:\/\//.test(a.link || "")
      ? `<a class="t" href="${esc(a.link)}" target="_blank" rel="noopener">${esc(a.title)}</a>`
      : `<span class="t">${esc(a.title)}</span>`;
    return `<li data-c="${c ? 1 : ""}" data-f="${f ? 1 : ""}" data-t="${esc(`${a.title} ${a.authors} ${a.journal}`.toLowerCase())}">` +
      `<span class="no">${n}</span><div>${title}<div class="au">${authorsHtml(a)}</div><div class="jr">${esc(a.journal)}` +
      (f ? ` <span class="flag f">${ko ? "제1저자" : "First author"}</span>` : "") + (c ? ` <span class="flag c">${ko ? "교신저자" : "Corresponding"}</span>` : "") +
      `</div></div></li>`;
  };
  return d.map((y) => `<div class="year" data-year="${esc(y.year)}"><h2>${esc(y.year)}</h2><ol>${y.articles.map(item).join("")}</ol></div>`).join("");
};
