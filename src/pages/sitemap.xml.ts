import { PATHS, SITE } from "../lib/i18n";

export const GET = () => {
  const alt = (p: string) =>
    `<xhtml:link rel="alternate" hreflang="en" href="${SITE}${p}"/>` +
    `<xhtml:link rel="alternate" hreflang="ko" href="${SITE}/ko${p}"/>` +
    `<xhtml:link rel="alternate" hreflang="x-default" href="${SITE}${p}"/>`;
  const urls = PATHS.flatMap((p) => [p, `/ko${p}`].map((u) => `  <url><loc>${SITE}${u}</loc>${alt(p)}</url>`));
  return new Response(
    `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n${urls.join("\n")}\n</urlset>\n`,
    { headers: { "Content-Type": "application/xml" } },
  );
};
