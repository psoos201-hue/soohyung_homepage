// Two languages, one set of pages. English lives at "/…", Korean at "/ko/…".
// src/pages/ko/*.astro only re-render the English page files; the page picks its text from the URL.
export const SITE = "https://www.soohyunglab.kr";

export const lang = (url: URL) => {
  const ko = /^\/ko(\/|$)/.test(url.pathname);
  return {
    ko,
    /** Text in the current language. */
    t: <T,>(en: T, kr: T): T => (ko ? kr : en),
    /** Internal link in the current language. */
    L: (path: string) => (ko ? `/ko${path}` : path),
    /** Path of this page without the language prefix, always ending in "/". */
    path: (url.pathname.replace(/^\/ko(?=\/|$)/, "").replace(/\/*$/, "") || "") + "/",
  };
};

export const PATHS = ["/", "/prof-soohyung-park/", "/research/", "/publications/", "/people/", "/opportunity/", "/project/", "/contact/"];
