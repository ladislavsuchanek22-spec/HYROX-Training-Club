// Společný sběr dat ze všech webů: přihlášky a formuláře jdou do jedné D1 databáze "sber-webu"
// (tabulka zaznamy: web, formular, jmeno, email, telefon, data JSON, stav). Stejný modul použijí i ostatní weby.
const MAX = 4000;
const CORE = ["jmeno", "email", "telefon", "souhlas", "formular", "jazyk", "stranka", "firma_web"];

const clean = (v, n = 300) => (v == null ? null : String(v).trim().slice(0, n) || null);

async function sha(text) {
  const d = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(text));
  return [...new Uint8Array(d)].slice(0, 12).map((b) => b.toString(16).padStart(2, "0")).join("");
}

function json(body, status = 200) {
  return new Response(JSON.stringify(body), {
    status,
    headers: { "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store" },
  });
}

export async function handleSber(req, env, web, allowedForms) {
  if (req.method !== "POST") return json({ ok: false, error: "method" }, 405);
  let f = {};
  const ct = req.headers.get("content-type") || "";
  try {
    if (ct.includes("application/json")) f = await req.json();
    else Object.assign(f, Object.fromEntries((await req.formData()).entries()));
  } catch {
    return json({ ok: false, error: "bad_request" }, 400);
  }
  // Past na roboty: skryté pole musí zůstat prázdné. Robot dostane "ok", ale nic se neuloží.
  if (f.firma_web) return json({ ok: true });

  const formular = clean(f.formular, 60);
  if (!formular || !allowedForms.includes(formular)) return json({ ok: false, error: "form" }, 400);
  const email = clean(f.email, 200);
  const jmeno = clean(f.jmeno, 120);
  if (!jmeno || !email || !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) return json({ ok: false, error: "invalid" }, 422);
  const souhlas = ["1", "on", "true", "ano", true, 1].includes(f.souhlas) ? 1 : 0;
  if (!souhlas) return json({ ok: false, error: "consent" }, 422);

  const extra = {};
  for (const [k, v] of Object.entries(f)) if (!CORE.includes(k) && v !== "" && v != null) extra[k.slice(0, 40)] = clean(v, 1000);
  let data = JSON.stringify(extra);
  if (data.length > MAX) data = data.slice(0, MAX);

  // Přes Netlify proxy (než se přepne doména) je skutečná IP v x-nf-client-connection-ip / x-forwarded-for
  const ip = req.headers.get("x-nf-client-connection-ip") || (req.headers.get("x-forwarded-for") || "").split(",")[0].trim() || req.headers.get("cf-connecting-ip") || "";
  const ipHash = ip ? await sha(ip + "|" + web) : null;
  if (ipHash) {
    const r = await env.SBER.prepare("SELECT COUNT(*) AS n FROM zaznamy WHERE ip_hash = ? AND vytvoreno > strftime('%Y-%m-%dT%H:%M:%SZ','now','-10 minutes')").bind(ipHash).first();
    if (r && r.n >= 5) return json({ ok: false, error: "rate" }, 429);
  }

  await env.SBER.prepare(
    "INSERT INTO zaznamy (web, formular, jmeno, email, telefon, jazyk, stranka, data, souhlas, ip_hash, ua) VALUES (?,?,?,?,?,?,?,?,?,?,?)"
  ).bind(web, formular, jmeno, email.toLowerCase(), clean(f.telefon, 40), clean(f.jazyk, 5), clean(f.stranka, 300), data, souhlas, ipHash, clean(req.headers.get("user-agent"), 200)).run();
  return json({ ok: true });
}
