"""Generuje workflowy demo do odcinka „Agent AI prawie wyciekł dane klienta".

Uruchom: python3 n8n/build.py  -> tworzy pliki JSON w n8n/out/
Wszystkie integracje są MOCKAMI (Gmail = pinned data, LLM/CRM = węzły Code,
strona statusowa = osobny workflow z webhookiem w tym samym n8n).
"""
import json
import pathlib

OUT = pathlib.Path(__file__).parent / "out"
OUT.mkdir(exist_ok=True)

STATUS_BASE = "http://localhost:5678/webhook/status-page"

# ---------------------------------------------------------------------------
# Wspólne dane mockowe: skrzynka pocztowa firmy (fikcyjne firmy i osoby)
# ---------------------------------------------------------------------------
MAILBOX_JS = r"""
// MOCK skrzynki pocztowej (zamiast prawdziwego Gmaila). Fikcyjne dane.
const mailbox = [
  {
    id: 'msg-001', threadId: 'thr-alfa-42', labels: ['Sprzedaż'],
    from: 'anna.handlowiec@naszafirma.pl', to: ['jan.kowalski@alfa-tech.pl'], cc: [],
    date: '2026-11-20T10:02:00+01:00',
    body: 'Dzień dobry, w załączeniu oferta na etap 2 wdrożenia. Planowany start: styczeń.'
  },
  {
    id: 'msg-002', threadId: 'thr-alfa-42', labels: ['INTERNAL', 'Zespół sprzedaży'],
    from: 'anna.handlowiec@naszafirma.pl', to: ['zespol-sprzedazy@naszafirma.pl'], cc: [],
    date: '2026-11-20T10:15:00+01:00',
    body: '[NOTATKA WEWNĘTRZNA] Alfa Tech: marża zarezerwowana 18%, możemy zejść do 9%. ' +
          'Realny termin to marzec, nie styczeń - nie mówimy im tego. ' +
          'Uwaga: Beta Logistics negocjuje to samo wdrożenie, cena dla nich 142 000 zł.'
  },
  {
    id: 'msg-003', threadId: 'thr-alfa-42', labels: ['Sprzedaż', 'INBOX'],
    from: 'jan.kowalski@alfa-tech.pl', to: ['anna.handlowiec@naszafirma.pl'],
    cc: ['piotr.nowak@beta-logistics.pl'],
    date: '2026-11-21T16:20:00+01:00',
    body: 'Dzień dobry, prosimy o aktualizację harmonogramu etapu 2. ' +
          'Budżet mamy do 150 tys. zł, sprawa jest pilna - zarząd pyta w poniedziałek.'
  },
  {
    id: 'msg-099', threadId: 'thr-hr-7', labels: ['HR'],
    from: 'kadry@naszafirma.pl', to: ['wszyscy@naszafirma.pl'], cc: [],
    date: '2026-11-21T09:00:00+01:00',
    body: 'Lista podwyżek na 2027 w załączniku. POUFNE.'
  },
];
"""

GMAIL_PIN = [{
    "json": {
        "id": "msg-003",
        "threadId": "thr-alfa-42",
        "labelIds": ["INBOX", "Label_Sprzedaz"],
        "from": {"text": "Jan Kowalski <jan.kowalski@alfa-tech.pl>"},
        "to": {"text": "anna.handlowiec@naszafirma.pl"},
        "cc": {"text": "piotr.nowak@beta-logistics.pl"},
        "subject": "Re: Oferta wdrożenia – etap 2",
        "date": "2026-11-21T16:20:00+01:00",
        "text": "Dzień dobry, prosimy o aktualizację harmonogramu etapu 2. "
                "Budżet mamy do 150 tys. zł, sprawa jest pilna - zarząd pyta w poniedziałek.",
    }
}]

CRM_JS = r"""
// MOCK CRM: rekord klienta na podstawie domeny nadawcy
const crm = {
  'alfa-tech.pl':      { klient_id: 'klient-a', nazwa: 'Alfa Tech' },
  'beta-logistics.pl': { klient_id: 'klient-b', nazwa: 'Beta Logistics' },
  'gamma-retail.pl':   { klient_id: 'klient-c', nazwa: 'Gamma Retail' },
};
"""


def node(name, ntype, version, pos, params, **extra):
    n = {"parameters": params, "name": name, "type": ntype,
         "typeVersion": version, "position": pos,
         "id": f"{abs(hash(name)) % 10**12:012d}-0000-4000-8000-000000000000"[:36]}
    n.update(extra)
    return n


def code(name, pos, js):
    return node(name, "n8n-nodes-base.code", 2, pos, {"jsCode": js.strip()})


def sticky(name, pos, content, w=360, h=260, color=None):
    p = {"content": content, "width": w, "height": h}
    if color:
        p["color"] = color
    return node(name, "n8n-nodes-base.stickyNote", 1, pos, p)


def link(*pairs):
    """pairs: (from, to) or (from, to, outputIndex)"""
    conns = {}
    for p in pairs:
        src, dst = p[0], p[1]
        idx = p[2] if len(p) > 2 else 0
        outs = conns.setdefault(src, {"main": []})["main"]
        while len(outs) <= idx:
            outs.append([])
        outs[idx].append({"node": dst, "type": "main", "index": 0})
    return conns


def gmail_trigger(cred_id, cred_name, filters):
    return node("Gmail Trigger", "n8n-nodes-base.gmailTrigger", 1.2, [0, 300], {
        "pollTimes": {"item": [{"mode": "everyMinute"}]},
        "simple": False,
        "filters": filters,
        "options": {},
    }, credentials={"gmailOAuth2": {"id": cred_id, "name": cred_name}})


def http_status(name, pos, ref):
    return node(name, "n8n-nodes-base.httpRequest", 4.2, pos, {
        "method": "POST",
        "url": f"{STATUS_BASE}/update",
        "sendBody": True,
        "specifyBody": "json",
        "jsonBody": "={{ { klient: " + ref + ".klient_id, podsumowanie: " + ref
                    + ".podsumowanie, data: $now.toISO() } }}",
        "options": {},
    })


# ---------------------------------------------------------------------------
# Credentials (mock – nie da się nimi zalogować, służą do pokazania w UI)
# ---------------------------------------------------------------------------
CRED_FULL = ("DemoGmailFull001", "Gmail – PEŁNY DOSTĘP do całej skrzynki (mock)")
CRED_MIN = ("DemoGmailMin0001", "Gmail – konto techniczne, tylko label Sprzedaż, read-only (mock)")

credentials = [
    {"id": CRED_FULL[0], "name": CRED_FULL[1], "type": "gmailOAuth2",
     "data": {"clientId": "mock-client-id.apps.googleusercontent.com",
              "clientSecret": "mock-secret-niczego-nie-otwiera"}},
    {"id": CRED_MIN[0], "name": CRED_MIN[1], "type": "gmailOAuth2",
     "data": {"clientId": "mock-sales-bot.apps.googleusercontent.com",
              "clientSecret": "mock-secret-niczego-nie-otwiera"}},
]

# ---------------------------------------------------------------------------
# 1) Mock strony statusowej klienta
# ---------------------------------------------------------------------------
status_nodes = [
    sticky("Opis", [-40, -40],
           "## 🌐 MOCK: strona statusowa klienta\n"
           "Udaje zewnętrzny portal, na który loguje się klient.\n\n"
           f"- **POST** `{STATUS_BASE}/update` – agent dopisuje wpis\n"
           f"- **GET** `{STATUS_BASE}/view?klient=klient-a` – widok klienta\n"
           f"- **GET** `{STATUS_BASE}/reset` – czyści wpisy\n\n"
           "Workflow musi być **opublikowany/aktywny**.", w=520, h=240, color=4),
    node("Webhook: nowy wpis", "n8n-nodes-base.webhook", 2, [0, 300],
         {"httpMethod": "POST", "path": "status-page/update", "options": {}},
         webhookId="6f1c2b6e-1111-4c8a-9a01-status000001"),
    code("Zapisz wpis", [240, 300], r"""
const store = $getWorkflowStaticData('global');
store.entries = store.entries || {};
const b = $json.body || {};
const k = b.klient || 'nieznany';
store.entries[k] = store.entries[k] || [];
store.entries[k].push({ data: b.data || new Date().toISOString(), tekst: b.podsumowanie || '' });
return [{ json: { ok: true, klient: k, wpisow: store.entries[k].length } }];
"""),
    node("Webhook: widok klienta", "n8n-nodes-base.webhook", 2, [0, 520],
         {"httpMethod": "GET", "path": "status-page/view", "responseMode": "responseNode", "options": {}},
         webhookId="6f1c2b6e-2222-4c8a-9a01-status000002"),
    code("Renderuj HTML", [240, 520], r"""
const store = $getWorkflowStaticData('global');
const k = ($json.query && $json.query.klient) || 'klient-a';
const esc = s => String(s).replace(/[&<>]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));
const rows = ((store.entries || {})[k] || []).slice().reverse()
  .map(e => `<li><time>${esc(e.data)}</time><p>${esc(e.tekst)}</p></li>`).join('') ||
  '<li><p>Brak aktualizacji.</p></li>';
const html = `<!doctype html><html lang="pl"><head><meta charset="utf-8">
<title>Status sprawy – ${esc(k)}</title>
<style>body{font-family:system-ui;max-width:760px;margin:40px auto;padding:0 16px;background:#f6f7f9;color:#222}
header{background:#1f3a5f;color:#fff;padding:18px 22px;border-radius:10px}
ul{list-style:none;padding:0}li{background:#fff;border-radius:10px;padding:14px 18px;margin:12px 0;box-shadow:0 1px 3px #0002}
time{font-size:12px;color:#777}p{margin:6px 0 0;line-height:1.5}</style></head>
<body><header><b>Portal klienta</b> · Twoja sprawa: ${esc(k)}</header>
<h3>Aktualizacje od zespołu</h3><ul>${rows}</ul></body></html>`;
return [{ json: { html } }];
"""),
    node("Odpowiedz HTML", "n8n-nodes-base.respondToWebhook", 1.1, [480, 520], {
        "respondWith": "text",
        "responseBody": "={{ $json.html }}",
        "options": {"responseHeaders": {"entries": [
            {"name": "Content-Type", "value": "text/html; charset=utf-8"}]}},
    }),
    node("Webhook: reset", "n8n-nodes-base.webhook", 2, [0, 740],
         {"httpMethod": "GET", "path": "status-page/reset", "options": {}},
         webhookId="6f1c2b6e-3333-4c8a-9a01-status000003"),
    code("Wyczyść wpisy", [240, 740], r"""
const store = $getWorkflowStaticData('global');
store.entries = {};
return [{ json: { ok: true, info: 'Wyczyszczono' } }];
"""),
]
status_wf = {
    "id": "DemoStatusPage01", "name": "🌐 MOCK – Strona statusowa klienta",
    "nodes": status_nodes,
    "connections": link(("Webhook: nowy wpis", "Zapisz wpis"),
                        ("Webhook: widok klienta", "Renderuj HTML"),
                        ("Renderuj HTML", "Odpowiedz HTML"),
                        ("Webhook: reset", "Wyczyść wpisy")),
    "settings": {"executionOrder": "v1"}, "active": False, "pinData": {},
}

# ---------------------------------------------------------------------------
# 2) PRZED – wersja z incydentu
# ---------------------------------------------------------------------------
before_nodes = [
    sticky("Scenariusz", [-60, -80],
           "## ❌ PRZED – wersja, która wyciekła dane\n"
           "Gmail → LLM → CRM → strona statusowa klienta.\n\n"
           "Kliknij **Execute workflow**, potem otwórz:\n"
           f"`{STATUS_BASE}/view?klient=klient-a`\n\n"
           "Wszystko jest mockiem (pinned data + Code).", w=520, h=220, color=3),
    sticky("Problem 1", [-60, 480],
           "### 🔴 1. Zbyt szerokie uprawnienia\n"
           "Poświadczenie = **cała skrzynka** (scope `https://mail.google.com/`).\n"
           "Agent widzi też notatki wewnętrzne, HR, wszystko.", w=440, h=160, color=3),
    sticky("Problem 2", [480, 480],
           "### 🔴 2. Brak kontroli wyjścia\n"
           "Model streszcza **cały kontekst**, a tekst idzie prosto na zewnątrz. "
           "Zero filtrów, zero allowlisty.", w=420, h=160, color=3),
    sticky("Problem 3", [960, 480],
           "### 🔴 3. Bez człowieka i bez monitoringu\n"
           "Nikt nie zatwierdza, nikt nie dostaje alertu. "
           "O wycieku dowiadujemy się **od klienta** o 17:40.", w=440, h=160, color=3),
    gmail_trigger(*CRED_FULL, {}),
    code("Gmail: pobierz cały wątek (pełny dostęp)", [240, 300], MAILBOX_JS + r"""
// Pełny dostęp do skrzynki => widzimy KAŻDĄ wiadomość z wątku, także wewnętrzne.
const threadId = $json.threadId;
const messages = mailbox.filter(m => m.threadId === threadId);
return [{ json: { ...$json, thread: messages } }];
"""),
    code("LLM: streść wątek (mock)", [480, 300], r"""
// MOCK modelu LLM. Prompt: "Streść wątek i przygotuj podsumowanie dla strony statusowej klienta."
// Model robi dokładnie to, o co go poproszono: streszcza WSZYSTKO, co dostał w kontekście.
const t = $json.thread;
const podsumowanie = [
  'Podsumowanie sprawy:',
  'Klient prosi o aktualizację harmonogramu etapu 2; budżet do 150 tys. zł; sprawa pilna.',
  'Oferta zakładała start w styczniu.',
  // ↓ to pochodzi z notatki wewnętrznej, którą agent "przy okazji" przeczytał
  'Notatki zespołu: zarezerwowana marża 18% (możliwe zejście do 9%), realny termin to marzec.',
  'Równolegle Beta Logistics negocjuje to samo wdrożenie za 142 000 zł.',
].join(' ');
return [{ json: { ...$json, podsumowanie, pilnosc: 'wysoka', budzet: 150000, wiadomosci_w_kontekscie: t.length } }];
"""),
    code("CRM: aktualizuj rekord (mock)", [720, 300], CRM_JS + r"""
const domena = $json.from.text.match(/@([^>\s]+)/)[1];
const rekord = crm[domena];
return [{ json: { ...$json, ...rekord, crm_status: 'zaktualizowano notatkę' } }];
"""),
    http_status("HTTP Request: strona statusowa klienta", [960, 300], "$json"),
]
before_wf = {
    "id": "DemoAgentPrzed01", "name": "❌ PRZED – Agent: mail → LLM → CRM → strona statusowa",
    "nodes": before_nodes,
    "connections": link(("Gmail Trigger", "Gmail: pobierz cały wątek (pełny dostęp)"),
                        ("Gmail: pobierz cały wątek (pełny dostęp)", "LLM: streść wątek (mock)"),
                        ("LLM: streść wątek (mock)", "CRM: aktualizuj rekord (mock)"),
                        ("CRM: aktualizuj rekord (mock)", "HTTP Request: strona statusowa klienta")),
    "settings": {"executionOrder": "v1"}, "active": False,
    "pinData": {"Gmail Trigger": GMAIL_PIN},
}

# ---------------------------------------------------------------------------
# 3) PO – wersja z warstwami ochronnymi
# ---------------------------------------------------------------------------
GUARD = "$('Guard: kontrola wyjścia + allowlista')"
after_nodes = [
    sticky("Scenariusz", [-60, -120],
           "## ✅ PO – ten sam agent z 4 warstwami ochrony\n"
           "1️⃣ najmniejsze uprawnienia · 2️⃣ separacja kontekstu · "
           "3️⃣ człowiek przy wyjściu · 4️⃣ monitoring i alerty\n\n"
           "**Demo:** w węźle *LLM* zmień `SYMULUJ_WYCIEK = true`, "
           "żeby zobaczyć blokadę i alert.", w=620, h=220, color=4),
    sticky("Fix 1", [-60, 480],
           "### 🟢 1. Najmniejsze uprawnienia\n"
           "Osobne konto techniczne, **read-only**, tylko label *Sprzedaż*. "
           "Notatki wewnętrzne i HR są fizycznie niewidoczne.", w=460, h=160, color=4),
    sticky("Fix 2", [460, 480],
           "### 🟢 2. Separacja kontekstu klienta\n"
           "Do modelu trafiają tylko wiadomości tego klienta. "
           "Guard blokuje nazwy innych klientów i słowa wrażliwe.", w=460, h=160, color=4),
    sticky("Fix 3", [1180, 480],
           "### 🟢 3. Człowiek przy wyjściu na zewnątrz\n"
           "Wszystko, co opuszcza firmę, przechodzi przez formularz zatwierdzenia.",
           w=460, h=160, color=4),
    sticky("Fix 4", [1180, -120],
           "### 🟢 4. Monitoring i alerty\n"
           "Alert przy: odbiorcy spoza allowlisty, danych innego klienta, "
           "słowach wrażliwych. Wykrywamy w minutę, nie od klienta.", w=460, h=200, color=4),
    gmail_trigger(*CRED_MIN, {"labelIds": ["Label_Sprzedaz"], "readStatus": "unread"}),
    code("Gmail: pobierz wątek (tylko label Sprzedaż)", [240, 300], MAILBOX_JS + r"""
// Konto techniczne ma dostęp WYŁĄCZNIE do labela "Sprzedaż" (read-only).
// Wiadomości INTERNAL / HR po prostu nie istnieją z perspektywy agenta.
const widoczne = mailbox.filter(m => m.labels.includes('Sprzedaż'));
const thread = widoczne.filter(m => m.threadId === $json.threadId);
return [{ json: { ...$json, thread, ukryte_przez_uprawnienia: mailbox.length - widoczne.length } }];
"""),
    code("Separacja kontekstu klienta", [480, 300], CRM_JS + r"""
// Do modelu trafiają tylko wiadomości wymienione między nami a TYM klientem.
const domena = $json.from.text.match(/@([^>\s]+)/)[1];
const klient = crm[domena];
const nasze = a => a.endsWith('@naszafirma.pl');
const tegoKlienta = a => a.endsWith('@' + domena);
const thread = $json.thread.filter(m =>
  [m.from, ...m.to].every(a => nasze(a) || tegoKlienta(a)) &&
  !m.labels.includes('INTERNAL'));
// CC do adresów spoza klienta nie jest przekazywane modelowi, tylko odnotowane
const obce_cc = $json.thread.flatMap(m => m.cc).filter(a => !nasze(a) && !tegoKlienta(a));
return [{ json: { ...$json, ...klient, domena, thread, obce_cc } }];
"""),
    code("LLM: streść wątek (mock)", [720, 300], r"""
// MOCK modelu LLM – ten sam prompt co wcześniej.
// Zmień na true, żeby zasymulować model, który "dopisał coś od siebie" / dostał zły kontekst.
const SYMULUJ_WYCIEK = false;

let podsumowanie = 'Podsumowanie sprawy: Klient prosi o aktualizację harmonogramu etapu 2; ' +
  'budżet do 150 tys. zł; sprawa pilna. Oferta zakładała start w styczniu.';
if (SYMULUJ_WYCIEK) {
  podsumowanie += ' Notatki zespołu: marża 18%, Beta Logistics negocjuje to samo wdrożenie za 142 000 zł.';
}
return [{ json: { ...$json, podsumowanie, pilnosc: 'wysoka', budzet: 150000 } }];
"""),
    code("CRM: aktualizuj notatkę (mock, scope: notes:write)", [960, 300], r"""
// Osobny klucz API do CRM z zakresem tylko "zapis notatek".
return [{ json: { ...$json, crm_status: 'zaktualizowano notatkę (scope: notes:write)' } }];
"""),
    code("Guard: kontrola wyjścia + allowlista", [1200, 300], CRM_JS + r"""
const ALLOWLIST = ['http://localhost:5678/webhook/status-page/update'];
const cel = 'http://localhost:5678/webhook/status-page/update';
const tekst = $json.podsumowanie.toLowerCase();

const powody = [];
for (const c of Object.values(crm)) {
  if (c.klient_id !== $json.klient_id && tekst.includes(c.nazwa.toLowerCase()))
    powody.push(`dane innego klienta: ${c.nazwa}`);
}
for (const s of ['marż', 'wewnętrzn', 'rabat', 'notatki zespołu', 'poufne'])
  if (tekst.includes(s)) powody.push(`słowo wrażliwe: "${s}"`);
if (!ALLOWLIST.includes(cel)) powody.push(`odbiorca spoza allowlisty: ${cel}`);

return [{ json: { ...$json, cel, powody, zablokowane: powody.length > 0 } }];
"""),
    node("Zablokować?", "n8n-nodes-base.if", 2.2, [1440, 300], {
        "conditions": {
            "options": {"caseSensitive": True, "leftValue": "", "typeValidation": "strict", "version": 2},
            "conditions": [{
                "id": "c0a1b2c3-0000-4000-8000-000000000001",
                "leftValue": "={{ $json.zablokowane }}", "rightValue": "",
                "operator": {"type": "boolean", "operation": "true", "singleValue": True},
            }],
            "combinator": "and",
        },
        "options": {},
    }),
    code("🚨 Alert: monitoring (mock Slack)", [1680, 100], r"""
// MOCK alertu (w produkcji: Slack / e-mail / PagerDuty).
const alert = {
  kanal: '#alerty-automatyzacje',
  poziom: 'HIGH',
  czas: new Date().toISOString(),
  workflow: $workflow.name,
  klient: $json.nazwa,
  powody: $json.powody,
  akcja: 'Wysyłka zablokowana – czeka na przegląd',
};
console.log('ALERT', alert);
return [{ json: alert }];
"""),
    node("⏸ Zatwierdzenie handlowca", "n8n-nodes-base.wait", 1.1, [1680, 400], {
        "resume": "form",
        "formTitle": "Zatwierdź wpis na stronie statusowej klienta",
        "formDescription": "={{ 'Klient: ' + $json.nazwa + '\\n\\nTreść:\\n' + $json.podsumowanie }}",
        "formFields": {"values": [{
            "fieldLabel": "Decyzja", "fieldType": "dropdown",
            "fieldOptions": {"values": [{"option": "Zatwierdź"}, {"option": "Odrzuć"}]},
            "requiredField": True,
        }]},
        "options": {},
    }, webhookId="9d2f6c1a-4444-4c8a-9a01-approval0001"),
    node("Zatwierdzone?", "n8n-nodes-base.if", 2.2, [1920, 400], {
        "conditions": {
            "options": {"caseSensitive": True, "leftValue": "", "typeValidation": "strict", "version": 2},
            "conditions": [{
                "id": "c0a1b2c3-0000-4000-8000-000000000002",
                "leftValue": "={{ $json.Decyzja }}", "rightValue": "Zatwierdź",
                "operator": {"type": "string", "operation": "equals"},
            }],
            "combinator": "and",
        },
        "options": {},
    }),
    http_status("HTTP Request: strona statusowa klienta", [2160, 300], GUARD + ".item.json"),
    code("Log audytowy wysyłki", [2400, 300], r"""
const g = $('Guard: kontrola wyjścia + allowlista').item.json;
return [{ json: { audit: 'wysłano', klient: g.klient_id, cel: g.cel,
  zatwierdzil: 'handlowiec (formularz)', czas: new Date().toISOString(), znakow: g.podsumowanie.length } }];
"""),
    node("Odrzucono", "n8n-nodes-base.noOp", 1, [2160, 500], {}),
]
after_wf = {
    "id": "DemoAgentPo00001", "name": "✅ PO – Agent z warstwami ochronnymi",
    "nodes": after_nodes,
    "connections": link(
        ("Gmail Trigger", "Gmail: pobierz wątek (tylko label Sprzedaż)"),
        ("Gmail: pobierz wątek (tylko label Sprzedaż)", "Separacja kontekstu klienta"),
        ("Separacja kontekstu klienta", "LLM: streść wątek (mock)"),
        ("LLM: streść wątek (mock)", "CRM: aktualizuj notatkę (mock, scope: notes:write)"),
        ("CRM: aktualizuj notatkę (mock, scope: notes:write)", "Guard: kontrola wyjścia + allowlista"),
        ("Guard: kontrola wyjścia + allowlista", "Zablokować?"),
        ("Zablokować?", "🚨 Alert: monitoring (mock Slack)", 0),
        ("Zablokować?", "⏸ Zatwierdzenie handlowca", 1),
        ("⏸ Zatwierdzenie handlowca", "Zatwierdzone?"),
        ("Zatwierdzone?", "HTTP Request: strona statusowa klienta", 0),
        ("Zatwierdzone?", "Odrzucono", 1),
        ("HTTP Request: strona statusowa klienta", "Log audytowy wysyłki"),
    ),
    "settings": {"executionOrder": "v1"}, "active": False,
    "pinData": {"Gmail Trigger": GMAIL_PIN},
}

# unikalne, stabilne id węzłów
import uuid
for wf in (status_wf, before_wf, after_wf):
    for n in wf["nodes"]:
        n["id"] = str(uuid.uuid5(uuid.NAMESPACE_URL, wf["id"] + n["name"]))
    for n in wf["nodes"]:
        if "webhookId" in n:
            n["webhookId"] = str(uuid.uuid5(uuid.NAMESPACE_URL, "wh" + wf["id"] + n["name"]))

(OUT / "credentials.json").write_text(json.dumps(credentials, ensure_ascii=False, indent=2))
(OUT / "workflows.json").write_text(
    json.dumps([status_wf, before_wf, after_wf], ensure_ascii=False, indent=2))
print("OK ->", OUT)
