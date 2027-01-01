"""Formuláře HYROX Training Club. Odesílají se na /api/sber (Worker) do společné databáze všech webů prihlasky-vsechny-weby na Cloudflare.

first_lesson(lang, clubs_default=None) – zájem o první lekci (hlavní stránka ve 4 jazycích, stránky měst)
competitors()                          – přihláška na HYROX for Competitors (česky, stránka /hyrox-for-competitors/)
CSS, JS                                – vložit jednou na stránku, kde je formulář
"""
import html

CONTACT = "info@hyrox-czech.cz"

CLUBS = [("prague5", "Praha · Na Knížecí"), ("prague3", "Praha · Vinohradská"), ("brno", "Brno · Campus"), ("ostrava", "Ostrava · Hrabová")]

T = {
    "cs": dict(eyebrow="Zájem o první lekci", h="Chceš to zkusit? Napiš nám.",
               lead="Nevíš, na kterou lekci jít nebo jak začít? Vyplň pár řádků a ozveme se ti s doporučením lekce a klubu.",
               name="Jméno a příjmení", email="E-mail", phone="Telefon (nepovinné)", club="Klub", exp="Tvoje zkušenost",
               exps=[("zero", "Začínám od nuly"), ("fit", "Trénuju, ale HYROX ne"), ("htc", "HYROX lekce znám"), ("race", "Závodím")],
               msg="Zpráva (nepovinné)", msg_ph="Na co se chceš zeptat? Kdy ti lekce vyhovují?",
               consent=f"Souhlasím se zpracováním osobních údajů, abyste se mi mohli ozvat. Správce: Ladislav Suchánek, IČO 73562769, {CONTACT}. Údaje nepředáváme dál a na požádání je smažeme.",
               send="Odeslat", sending="Odesílám…", ok="Díky! Máme to. Ozveme se ti co nejdřív, většinou do 2 pracovních dnů.",
               err="Odeslání se nepovedlo. Zkus to prosím znovu, nebo napiš na " + CONTACT + ".",
               invalid="Vyplň prosím jméno, platný e-mail a souhlas.", choose="Vyber…"),
    "en": dict(eyebrow="Try your first class", h="Want to give it a go? Drop us a line.",
               lead="Not sure which class to pick or how to start? Fill in a few lines and we'll get back to you with a class and club that fit.",
               name="Full name", email="Email", phone="Phone (optional)", club="Club", exp="Your experience",
               exps=[("zero", "Starting from zero"), ("fit", "I train, but not HYROX"), ("htc", "I know HYROX classes"), ("race", "I race")],
               msg="Message (optional)", msg_ph="Anything you want to ask? Which times suit you?",
               consent=f"I agree to the processing of my personal data so you can get back to me. Controller: Ladislav Suchánek, IČO 73562769, {CONTACT}. We don't share your data and delete it on request.",
               send="Send", sending="Sending…", ok="Thanks! Got it. We'll be in touch soon, usually within 2 working days.",
               err="Sending failed. Please try again or email " + CONTACT + ".",
               invalid="Please fill in your name, a valid email and the consent.", choose="Choose…"),
    "de": dict(eyebrow="Erste Stunde", h="Lust, es auszuprobieren? Schreib uns.",
               lead="Du weißt nicht, welcher Kurs passt oder wie du anfängst? Füll ein paar Zeilen aus und wir melden uns mit einer Empfehlung für Kurs und Club.",
               name="Vor- und Nachname", email="E-Mail", phone="Telefon (optional)", club="Club", exp="Deine Erfahrung",
               exps=[("zero", "Ich fange bei null an"), ("fit", "Ich trainiere, aber kein HYROX"), ("htc", "Ich kenne HYROX-Kurse"), ("race", "Ich laufe Rennen")],
               msg="Nachricht (optional)", msg_ph="Was möchtest du wissen? Welche Zeiten passen dir?",
               consent=f"Ich stimme der Verarbeitung meiner personenbezogenen Daten zu, damit ihr euch melden könnt. Verantwortlich: Ladislav Suchánek, IČO 73562769, {CONTACT}. Wir geben die Daten nicht weiter und löschen sie auf Wunsch.",
               send="Senden", sending="Wird gesendet…", ok="Danke! Angekommen. Wir melden uns bald, meist innerhalb von 2 Werktagen.",
               err="Senden fehlgeschlagen. Bitte versuch es noch einmal oder schreib an " + CONTACT + ".",
               invalid="Bitte Name, gültige E-Mail und Zustimmung ausfüllen.", choose="Auswählen…"),
    "pl": dict(eyebrow="Pierwsze zajęcia", h="Chcesz spróbować? Napisz do nas.",
               lead="Nie wiesz, na które zajęcia pójść albo jak zacząć? Wypełnij kilka pól, a odezwiemy się z propozycją zajęć i klubu.",
               name="Imię i nazwisko", email="E-mail", phone="Telefon (opcjonalnie)", club="Klub", exp="Twoje doświadczenie",
               exps=[("zero", "Zaczynam od zera"), ("fit", "Trenuję, ale nie HYROX"), ("htc", "Znam zajęcia HYROX"), ("race", "Startuję w zawodach")],
               msg="Wiadomość (opcjonalnie)", msg_ph="O co chcesz zapytać? Jakie godziny ci pasują?",
               consent=f"Wyrażam zgodę na przetwarzanie moich danych osobowych, abyście mogli się ze mną skontaktować. Administrator: Ladislav Suchánek, IČO 73562769, {CONTACT}. Nie przekazujemy danych dalej i usuwamy je na życzenie.",
               send="Wyślij", sending="Wysyłam…", ok="Dzięki! Mamy to. Odezwiemy się wkrótce, zwykle w ciągu 2 dni roboczych.",
               err="Nie udało się wysłać. Spróbuj ponownie albo napisz na " + CONTACT + ".",
               invalid="Wypełnij imię, poprawny e-mail i zgodę.", choose="Wybierz…"),
}

CSS = """<style>
.lead-sec .wrap{display:grid;grid-template-columns:.9fr 1.1fr;gap:48px;align-items:start}
.lead-sec h2{margin:10px 0 18px}
.lead-form{background:var(--surface);border:1px solid var(--line);border-radius:var(--radius);padding:clamp(20px,3vw,32px);display:grid;gap:14px}
.lead-form .row{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.lead-form label{display:grid;gap:6px;font:600 12px/1.2 var(--f-mono);letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}
.lead-form input,.lead-form select,.lead-form textarea{width:100%;font:500 16px/1.4 var(--f-body);color:var(--fg);background:var(--bg);border:1px solid var(--line);border-radius:var(--radius);padding:12px 14px;text-transform:none;letter-spacing:0}
.lead-form textarea{min-height:96px;resize:vertical}
.lead-form input:focus,.lead-form select:focus,.lead-form textarea:focus{outline:2px solid var(--yellow);outline-offset:1px;border-color:transparent}
.lead-form .consent{display:flex;gap:10px;align-items:flex-start;font:400 13px/1.45 var(--f-body);letter-spacing:0;text-transform:none;color:var(--muted)}
.lead-form .consent input{width:18px;height:18px;flex:none;margin-top:2px;accent-color:var(--yellow)}
.lead-form .hp{position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden}
.lead-form button{justify-self:start}
.lead-form .msg{font-size:15px;min-height:1.2em}
.lead-form .msg.ok{color:var(--yellow);font-weight:600}
.lead-form .msg.err{color:#ff8a9d}
.lead-form.done .field{display:none}
@media (max-width:860px){.lead-sec .wrap{grid-template-columns:1fr;gap:28px}.lead-form .row{grid-template-columns:1fr}}
</style>"""

JS = """<script>
(function(){
  document.querySelectorAll('form.lead-form').forEach(function(f){
    var msg=f.querySelector('.msg'), btn=f.querySelector('button[type=submit]');
    f.addEventListener('submit',function(e){
      e.preventDefault();
      var d=f.dataset;
      var fd=new FormData(f);
      if(!fd.get('jmeno')||!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]{2,}$/.test(fd.get('email')||'')||!fd.get('souhlas')){msg.className='msg err';msg.textContent=d.invalid;return;}
      fd.set('stranka',location.pathname);fd.set('odkud',location.href);
      btn.disabled=true;var label=btn.textContent;btn.textContent=d.sending;msg.textContent='';
      fetch('/api/sber',{method:'POST',body:fd}).then(function(r){return r.json().then(function(j){if(!r.ok||!j.ok)throw new Error(j.error||r.status);});})
      .then(function(){f.classList.add('done');msg.className='msg ok';msg.textContent=d.ok;
        try{window.gtag&&gtag('event','generate_lead',{form_name:fd.get('formular')});}catch(_){}})
      .catch(function(){msg.className='msg err';msg.textContent=d.err;btn.disabled=false;btn.textContent=label;});
    });
  });
})();
</script>"""


def _e(s):
    return html.escape(s, quote=True)


def _form(lang, formular, fields, t):
    return f"""<form class="lead-form" novalidate data-ok="{_e(t['ok'])}" data-err="{_e(t['err'])}" data-invalid="{_e(t['invalid'])}" data-sending="{_e(t['sending'])}">
        <input type="hidden" name="formular" value="{formular}"><input type="hidden" name="jazyk" value="{lang}">
        <label class="hp" aria-hidden="true">Web<input name="firma_web" tabindex="-1" autocomplete="off"></label>
        {fields}
        <label class="consent field"><input type="checkbox" name="souhlas" value="1" required><span>{t['consent']}</span></label>
        <button class="btn btn-red field" type="submit">{t['send']}</button>
        <p class="msg" role="status" aria-live="polite"></p>
      </form>"""


def _contact(t):
    return f"""<div class="row field">
          <label>{t['name']}<input name="jmeno" autocomplete="name" required maxlength="120"></label>
          <label>{t['email']}<input name="email" type="email" autocomplete="email" required maxlength="200"></label>
        </div>"""


def first_lesson(lang, club_default=None):
    t = T[lang]
    opts = "".join(f'<option value="{k}"{" selected" if k == club_default else ""}>{v}</option>' for k, v in CLUBS)
    exps = "".join(f'<option value="{k}">{v}</option>' for k, v in t["exps"])
    fields = _contact(t) + f"""
        <div class="row field">
          <label>{t['phone']}<input name="telefon" type="tel" autocomplete="tel" maxlength="40"></label>
          <label>{t['club']}<select name="klub"><option value="">{t['choose']}</option>{opts}</select></label>
        </div>
        <label class="field">{t['exp']}<select name="zkusenost"><option value="">{t['choose']}</option>{exps}</select></label>
        <label class="field">{t['msg']}<textarea name="zprava" maxlength="1000" placeholder="{_e(t['msg_ph'])}"></textarea></label>"""
    return f"""
  <section class="lead-sec" id="prvni-lekce">
    <div class="wrap">
      <div>
        <p class="eyebrow">{t['eyebrow']}</p>
        <h2>{t['h']}</h2>
        <p class="lead">{t['lead']}</p>
      </div>
      {_form(lang, "prvni-lekce", fields, t)}
    </div>
  </section>
"""


def competitors():
    t = dict(T["cs"])
    t.update(ok="Díky! Přihlášku máme. Ozveme se ti s termíny a dalším postupem, většinou do 2 pracovních dnů.")
    fields = _contact(t) + f"""
        <div class="row field">
          <label>{t['phone']}<input name="telefon" type="tel" autocomplete="tel" maxlength="40"></label>
          <label>Kde chceš trénovat<select name="klub"><option value="">{t['choose']}</option><option value="obe">Obě lekce (doporučeno)</option><option value="prague3">Vinohradská</option><option value="prague5">Na Knížecí</option></select></label>
        </div>
        <div class="row field">
          <label>Kolik HYROX závodů máš za sebou<select name="zavody"><option value="">{t['choose']}</option><option value="0">Zatím žádný, chystám se na první</option><option value="1">1</option><option value="2-3">2–3</option><option value="4+">4 a víc</option></select></label>
          <label>Nejlepší čas a kategorie (nepovinné)<input name="nejlepsi_cas" maxlength="60" placeholder="např. 1:18:30 Open"></label>
        </div>
        <label class="field">Na jaký závod se chystáš<input name="cilovy_zavod" maxlength="120" placeholder="např. HYROX Vídeň, březen 2027"></label>
        <label class="field">{t['msg']}<textarea name="zprava" maxlength="1000" placeholder="Co ti v závodě chybí nejvíc? Cokoli, co bychom měli vědět."></textarea></label>"""
    return f"""
  <section class="lead-sec" id="prihlaska">
    <div class="wrap">
      <div>
        <p class="eyebrow">Přihláška</p>
        <h2>Chceš do HYROX for Competitors?</h2>
        <p class="lead">Lekce má 16 míst. Vyplň přihlášku a ozveme se ti s termíny a dalším postupem. Rezervace konkrétní lekce pak probíhá v aplikaci Moje Form Factory.</p>
      </div>
      {_form("cs", "competitors", fields, t)}
    </div>
  </section>
"""
