// HYROX Training Club na Cloudflare Workers (statické soubory + pár pravidel z netlify.toml).
// Portál 12 Weeks (přihlášení Netlify Identity + PDF přes /api/portal-files) zatím běží na Netlify,
// Worker na něj tyto adresy přeposílá, takže pro návštěvníka je vše na hyroxtrainingclub.cz.
import { handleSber } from "./sber.js";

const NETLIFY = "https://main--hyrox-training-club.netlify.app";
const CANON = "hyroxtrainingclub.cz";

const SECURITY = {
  "Strict-Transport-Security": "max-age=31536000",
  "X-Content-Type-Options": "nosniff",
  "X-Frame-Options": "SAMEORIGIN",
  "Referrer-Policy": "strict-origin-when-cross-origin",
  "Permissions-Policy": "camera=(), microphone=(), geolocation=()",
  "Content-Security-Policy": "frame-ancestors 'self'; base-uri 'self'; object-src 'none'; upgrade-insecure-requests",
};

function withHeaders(res, extra = {}) {
  const r = new Response(res.body, res);
  for (const [k, v] of Object.entries({ ...SECURITY, ...extra })) r.headers.set(k, v);
  return r;
}

async function notFound(env, req) {
  const res = await env.ASSETS.fetch(new Request(new URL("/404.html", req.url)));
  return withHeaders(new Response(res.ok ? res.body : "Not found", { status: 404, headers: { "Content-Type": "text/html; charset=utf-8" } }));
}

export default {
  async fetch(req, env) {
    const url = new URL(req.url);

    // www -> hlavní doména
    if (url.hostname === "www." + CANON) {
      url.hostname = CANON;
      return Response.redirect(url.toString(), 301);
    }

    // PDF a zdrojáky nikdy napřímo
    if (/^\/(portal-files|netlify|_build|worker)(\/|$)/.test(url.pathname)) return notFound(env, req);

    // Přihlášky a formuláře -> společná databáze všech webů (prihlasky-vsechny-weby)
    if (url.pathname === "/api/sber") return handleSber(req, env, "hyroxtrainingclub.cz", "Souhlas se zpracováním osobních údajů pro odpověď na dotaz (správce Ladislav Suchánek, IČO 73562769, info@hyrox-czech.cz)");

    // Portál: přihlášení a PDF obsluhuje Netlify
    if (url.pathname.startsWith("/.netlify/") || url.pathname.startsWith("/api/portal-files")) {
      const target = NETLIFY + url.pathname + url.search;
      const init = { method: req.method, headers: new Headers(req.headers), redirect: "manual" };
      init.headers.delete("host");
      if (!["GET", "HEAD"].includes(req.method)) init.body = await req.arrayBuffer();
      const res = await fetch(target, init);
      const out = new Response(res.body, res);
      out.headers.set("Cache-Control", "no-store");
      return out;
    }

    const res = await env.ASSETS.fetch(req);
    if (res.status === 404) return notFound(env, req);
    const extra = url.pathname.startsWith("/img/") ? { "Cache-Control": "public, max-age=604800" } : {};
    return withHeaders(res, extra);
  },
};
