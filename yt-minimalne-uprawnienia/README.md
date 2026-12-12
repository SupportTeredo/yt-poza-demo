# Agent AI, który prawie wyciekł dane klienta

Materiały do odcinków 1 i 2 kanału **Poza Demo**, seria „AI pod kontrolą”.

Agent w n8n czyta maile klienta, streszcza je i wysyła podsumowanie na stronę statusową. Ma dostęp do całej skrzynki, więc do streszczenia trafiają wewnętrzne notatki o innym kliencie. Demo pokazuje ten przebieg i wersję po naprawie.

**To scenariusz hipotetyczny.** Firmy, osoby, adresy i kwoty są zmyślone. Gmail, LLM, CRM i strona statusowa to atrapy: nic nie łączy się z prawdziwą pocztą ani z modelem, a dane logowania w `credentials.json` niczego nie otwierają.

## Zawartość

| Plik | Co to jest |
|---|---|
| `Lista_kontrolna_agent_AI.pdf` | lista do odhaczenia przed uruchomieniem agenta (2 strony) |
| `n8n/out/workflows.json` | trzy workflow: atrapa strony statusowej, wersja przed naprawą i po naprawie |
| `n8n/out/credentials.json` | fałszywe poświadczenia Gmail, widać tylko nazwę i zakres |
| `n8n/build.py` | generator obu plików JSON |

## Uruchomienie demo

Polecenia zakładają n8n w kontenerze Dockera o nazwie `n8n`, dostępny pod `http://localhost:5678`.

```bash
cd yt-minimalne-uprawnienia
docker cp n8n/out/workflows.json n8n:/tmp/workflows.json
docker cp n8n/out/credentials.json n8n:/tmp/credentials.json
docker exec n8n n8n import:credentials --input=/tmp/credentials.json
docker exec n8n n8n import:workflow --input=/tmp/workflows.json
docker exec n8n n8n publish:workflow --id=DemoStatusPage01
```

Po publikacji zrestartuj kontener (`docker restart n8n`). Jeśli Twoja wersja n8n nie zna `publish:workflow`, włącz workflow „MOCK – Strona statusowa klienta” w interfejsie.

## Przebieg

1. Wyczyść stronę: `http://localhost:5678/webhook/status-page/reset`.
2. Uruchom workflow **PRZED** (*Execute workflow*) i otwórz `http://localhost:5678/webhook/status-page/view?klient=klient-a`. Na stronie klienta widać marżę, wewnętrzny termin i dane drugiej firmy.
3. Wyczyść stronę i uruchom **PO**. Otwórz formularz zatwierdzenia (link w węźle Wait) i wybierz „Zatwierdź”. Na stronę trafia tylko czyste podsumowanie.
4. W węźle *LLM* workflow **PO** ustaw `SYMULUJ_WYCIEK = true`. Kontrola wyjścia blokuje wysyłkę i tworzy alert.
