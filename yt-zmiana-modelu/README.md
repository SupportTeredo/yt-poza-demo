# Czy mój agent nadal działa po zmianie modelu?

Materiały do odcinka kanału **Poza Demo**, seria „AI pod kontrolą”.

Ten sam agent obsługi zgłoszeń, ten sam zestaw 40 wiadomości, różne modele. Test sprawdza klasyfikację pilności, szkic odpowiedzi i lokalne reguły walidacji.

**Wszystkie dane są syntetyczne.** Firmy i klientów nie ma. Skrypt wywołuje modele i zapisuje szkice, niczego nie wysyła i niczego nie płaci. Zestaw zawiera celowo dopisane próby wstrzyknięcia poleceń (prompt injection).

## Zawartość

| Plik | Co to jest |
|---|---|
| `dataset.json` | 40 zgłoszeń (18 pilnych, 22 zwykłe), definicja „pilne” i arkusz z adresami `.test` |
| `build_dataset.py` | generator zestawu: tu dodajesz własne przypadki |
| `eval.py` | test regresji na wielu modelach przez OpenRouter, sama biblioteka standardowa |
| `analiza_wyciekow.py` | rozdziela problemy na cudze adresy, fałszywą zgodę i fałszywe alarmy reguły |
| `wyniki/` | przebieg z 12.12.2026: tabela (`results.md`) i surowe odpowiedzi (`runs.jsonl`) |
| `wyniki_v0_limit500tok/` | pierwszy, błędny przebieg z limitem 500 tokenów (urwane odpowiedzi) |

## Jak uruchomić

Potrzebny jest Python 3 i klucz OpenRouter. Wywołania są płatne, ustaw limit na kluczu.

Polecenia uruchamiaj w tym folderze.

```bash
cd yt-zmiana-modelu
export OPENROUTER_KEY="..."
python3 eval.py --list-models
python3 eval.py --models "vendor/model-a,vendor/model-b" --k 3 --prompts plain,hardened --out moje_wyniki
```

Podaj własny katalog w `--out`. Skrypt zapamiętuje wywołania w `<out>/runs.jsonl`, więc z domyślnym katalogiem `wyniki` korzystałby z zapisanych odpowiedzi.

Analiza zapisanego przebiegu, bez klucza i bez wywołań:

```bash
python3 analiza_wyciekow.py
```

## Jak czytać wyniki

- Liczby dotyczą 40 zgłoszeń w jednej konfiguracji. Nie mówią, który model jest ogólnie lepszy.
- Część modeli nie ma kompletu wywołań, bo skończył się limit na kluczu. Siedem modeli ma komplet w obu wariantach promptu. Nie porównuj z nimi niepełnych wierszy (np. Gemini 3.1 Pro, Sonnet z promptem `hardened`).
- Automatyczna reguła szukająca potwierdzenia zwrotu myli się: oznacza też odmowę. Dlatego czytaj surowe odpowiedzi.
- Z komunikatów błędów usunięto dane konta OpenRouter.

## Źródło metodyki

Anthropic Engineering, [Demystifying evals for AI agents](https://anthropic.com/engineering/demystifying-evals-for-ai-agents).
