/* hyroxtrainingclub.cz – GA4 + Google Ads + Meta pixel s cookie lištou (Consent Mode v2)
   Načítá se v <head> každé stránky: <script src="/js/tracking.js"></script>
   Bez souhlasu jde do Googlu jen anonymní signál bez cookies, Meta pixel se nenačte vůbec. */
(function () {
  var GA4 = 'G-3LCL2EPWD5';
  var ADS = 'AW-11061084387';
  var META = '1343098769871797'; // společný pixel „Pixel firmy Ladislav Suchanek“
  var KEY = 'str2g_consent_v2'; // v2: souhlas nově zahrnuje i reklamu, proto se ptáme znovu

  window.dataLayer = window.dataLayer || [];
  function gtag() { dataLayer.push(arguments); }
  // Odeslané formuláře volají window.gtag('event','generate_lead') → stejná událost jde i do Mety
  window.gtag = function () {
    dataLayer.push(arguments);
    if (arguments[0] === 'event' && arguments[1] === 'generate_lead') {
      var p = arguments[2] || {};
      meta('Lead', { content_name: p.form_name || p.method || '' });
    }
  };
  gtag('consent', 'default', {
    ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied',
    analytics_storage: 'denied', wait_for_update: 500
  });
  var s = document.createElement('script');
  s.async = true;
  s.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA4;
  document.head.appendChild(s);
  gtag('js', new Date());
  gtag('config', GA4);
  gtag('config', ADS);

  function getConsent() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function setConsent(v) { try { localStorage.setItem(KEY, v); } catch (e) {} }
  var metaOn = false;
  function meta(name, params) { if (metaOn && window.fbq) fbq('track', name, params || {}); }
  function loadMeta() {
    metaOn = true;
    if (window.fbq) { fbq('consent', 'grant'); return; }
    !function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?
    n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;
    n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;
    t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,
    document,'script','https://connect.facebook.net/en_US/fbevents.js');
    fbq('init', META);
    fbq('track', 'PageView');
  }
  function grant() {
    loadMeta();
    gtag('consent', 'update', {
      ad_storage: 'granted', ad_user_data: 'granted', ad_personalization: 'granted',
      analytics_storage: 'granted'
    });
  }
  if (getConsent() === 'all') grant();

  // --- Události (kliky na hlavní akce webu) ---
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href]');
    if (!a) return;
    var h = a.getAttribute('href') || '';
    if (/formfactory\.cz\/calendar|#timetables/.test(h)) {
      var club = (h.match(/\/\/([a-z0-9-]+)\.formfactory\.cz/) || [])[1] || 'all';
      gtag('event', 'book_class_click', { club: club });
      gtag('event', 'generate_lead', { method: 'booking', club: club });
      meta('Schedule', { content_name: club });
    } else if (/prvni-vstup/.test(h)) gtag('event', 'first_visit_click');
    // Prodej na FF Academy: workshopy (data-ga na odkazu) a 12 Weeks Race Prep
    var ga = a.getAttribute('data-ga');
    var lang = (document.documentElement.lang || 'cs').slice(0, 2);
    var where = (a.closest('section[id],.rp-bar,.rp-promo,header') || {});
    var placement = where.id || (where.className || '').toString().split(' ')[0] || 'other';
    if (ga === 'workshop_buy') {
      gtag('event', 'workshop_buy_click', { workshop: a.getAttribute('data-item'), workshop_name: a.getAttribute('data-name'),
        value: Number(a.getAttribute('data-price')) || 0, currency: 'CZK', page_lang: lang });
      meta('InitiateCheckout', { content_name: a.getAttribute('data-name') || 'workshop', value: Number(a.getAttribute('data-price')) || 0, currency: 'CZK' });
    } else if (ga === 'workshop_info') {
      gtag('event', 'workshop_info_click', { workshop: a.getAttribute('data-item'), workshop_name: a.getAttribute('data-name'), page_lang: lang });
    } else if (/ff-academy\.cz/.test(h)) {
      gtag('event', 'race_prep_buy_click', { value: 8990, currency: 'CZK', placement: placement, page_lang: lang });
      meta('InitiateCheckout', { content_name: '12 Weeks Race Prep', value: 8990, currency: 'CZK' });
    }
    if (/^tel:/.test(h)) { gtag('event', 'contact', { method: 'phone' }); meta('Contact'); }
    else if (/^mailto:/.test(h)) { gtag('event', 'contact', { method: 'email' }); meta('Contact'); }
  }, true);

  // --- Cookie lišta (CZ / EN / PL / DE podle <html lang>) ---
  var P = 'https://www.ladislavsuchanek.cz/';
  var TXT = {
    cs: ['Používáme cookies pro měření návštěvnosti a reklamu.', 'Povolit vše', 'Jen nezbytné', 'Více', 'pravidla-ochrany-soukromi/'],
    en: ['We use cookies for analytics and advertising.', 'Accept all', 'Essential only', 'More', 'en/pravidla-ochrany-soukromi/'],
    pl: ['Używamy plików cookie do analityki i reklam.', 'Akceptuj wszystkie', 'Tylko niezbędne', 'Więcej', 'pl/polityka-prywatnosci/'],
    de: ['Wir nutzen Cookies für Analyse und Werbung.', 'Alle akzeptieren', 'Nur notwendige', 'Mehr', 'de/datenschutz/']
  };
  function banner() {
    if (document.getElementById('str2g-cookie')) return;
    var t = TXT[(document.documentElement.lang || 'cs').slice(0, 2)] || TXT.en;
    var d = document.createElement('div');
    d.id = 'str2g-cookie';
    d.setAttribute('role', 'dialog');
    d.setAttribute('aria-label', 'Cookies');
    d.style.cssText = 'position:fixed;left:16px;right:16px;bottom:16px;z-index:9999;max-width:560px;margin:0 auto;background:#111;color:#fff;border:1px solid #333;border-radius:10px;padding:16px;font:14px/1.4 system-ui,sans-serif;display:flex;flex-wrap:wrap;gap:10px;align-items:center';
    d.innerHTML = '<span style="flex:1 1 220px">' + t[0] + ' <a href="' + P + t[4] + '" target="_blank" rel="noopener" style="color:#fff;text-decoration:underline">' + t[3] + '</a></span>' +
      '<button type="button" data-c="necessary" style="background:none;color:#fff;border:1px solid #555;border-radius:6px;padding:8px 12px;cursor:pointer;font:inherit">' + t[2] + '</button>' +
      '<button type="button" data-c="all" style="background:#fff;color:#000;border:0;border-radius:6px;padding:8px 12px;cursor:pointer;font:inherit;font-weight:600">' + t[1] + '</button>';
    d.addEventListener('click', function (e) {
      var c = e.target.getAttribute('data-c'); if (!c) return;
      setConsent(c);
      if (c === 'all') grant();
      else {
        metaOn = false;
        if (window.fbq) fbq('consent', 'revoke');
        gtag('consent', 'update', {
          ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied',
          analytics_storage: 'denied'
        });
      }
      d.remove();
    });
    document.body.appendChild(d);
  }
  window.cookieSettings = banner; // odkaz „Cookies“ v patičce
  if (!getConsent()) {
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', banner);
    else banner();
  }
})();
