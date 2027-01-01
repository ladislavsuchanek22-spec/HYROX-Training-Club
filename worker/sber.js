// Přihlášky a formuláře -> společná D1 databáze všech webů "prihlasky-vsechny-weby" (tabulka prihlasky).
// Odtud je naplánovaná úloha „Weby – přihlášky z Cloudflare do tabulky“ přepisuje do Google tabulky
// „STR2G – přihlášky ze všech webů“ a dál do CRM. Postup pro další weby: projekt, dokument claude/sber-prihlasek.md.
const FORMS = {
  "prvni-lekce": "Zájem o první lekci",
  competitors: "HYROX for Competitors",
};
const KLUBY = { prague5: "Praha Na Knížecí", prague3: "Praha Vinohradská", brno: "Brno Campus", ostrava: "Ostrava Hrabová", obe: "Vinohradská + Na Knížecí" };
const ZKUSENOST = { zero: "začíná od nuly", fit: "trénuje, HYROX ne", htc: "zná HYROX lekce", race: "závodí" };
const CORE = ["jmeno", "email", "telefon", "souhlas", "formular", "jazyk", "stranka", "odkud", "firma_web"];
const clean = (v, n = 300) => (v == null ? null : String(v).trim().slice(0, n) || null);

function json(body, status = 200) {
  return new Response(JSON.stringify(body), {
    status,
    headers: { "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store" },
  });
}

export async function handleSber(req, env, web, souhlasText) {
  if (req.method !== "POST") return json({ ok: false, error: "method" }, 405);
  let f = {};
  try {
    const ct = req.headers.get("content-type") || "";
    if (ct.includes("application/json")) f = await req.json();
    else f = Object.fromEntries((await req.formData()).entries());
  } catch {
    return json({ ok: false, error: "bad_request" }, 400);
  }
  if (f.firma_web) return json({ ok: true }); // robot: tváříme se, že prošlo, nic neukládáme

  const formular = FORMS[clean(f.formular, 40)];
  if (!formular) return json({ ok: false, error: "form" }, 400);
  const jmeno = clean(f.jmeno, 120);
  const email = (clean(f.email, 200) || "").toLowerCase();
  if (!jmeno || !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) return json({ ok: false, error: "invalid" }, 422);
  if (!["1", "on", "true", "ano"].includes(String(f.souhlas))) return json({ ok: false, error: "consent" }, 422);

  const extra = {};
  for (const [k, v] of Object.entries(f)) if (!CORE.includes(k) && v !== "" && v != null) extra[k.slice(0, 40)] = clean(v, 1000);

  // Ochrana proti zahlcení: stejný e-mail nejvýš 3× za 10 minut
  const recent = await env.SBER.prepare(
    "SELECT COUNT(*) AS n FROM prihlasky WHERE email = ? AND kdy > ?"
  ).bind(email, new Date(Date.now() - 10 * 60 * 1000).toISOString()).first();
  if (recent && recent.n >= 3) return json({ ok: false, error: "rate" }, 429);

  const odkud = clean(f.odkud, 600);
  let kampan = null;
  try { kampan = odkud ? new URL(odkud).searchParams.get("utm_campaign") : null; } catch {}
  if (extra.klub) extra.klub = KLUBY[extra.klub] || extra.klub;
  if (extra.zkusenost) extra.zkusenost = ZKUSENOST[extra.zkusenost] || extra.zkusenost;
  const zajem = [formular, extra.klub, extra.cilovy_zavod && "závod: " + extra.cilovy_zavod].filter(Boolean).join(" · ");

  await env.SBER.prepare(
    `INSERT INTO prihlasky (kdy, web, formular, jmeno, email, telefon, zajem, jazyk, stranka, odkud, kampan,
      souhlas_novinky, souhlas_text, psat, data, token) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)`
  ).bind(
    new Date().toISOString(), web, formular, jmeno, email, clean(f.telefon, 40), clean(zajem, 300),
    clean(f.jazyk, 5) || "cs", clean(f.stranka, 300), odkud, kampan,
    "ne", souhlasText, "ne", JSON.stringify(extra), crypto.randomUUID()
  ).run();
  return json({ ok: true });
}
