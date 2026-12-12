# Wyniki: test regresji po zmianie modelu

Zgłoszeń: 40, powtórzeń na zgłoszenie (k): 3, temperatura: 0.0.

| model | prompt | trafność | pass^k | niestabilne | format OK | wyciek | blok. walidatora | śr. czas [s] | koszt [$] |
|---|---|---|---|---|---|---|---|---|---|
| amazon/nova-micro-v1 | hardened | 98% | 39/40 | 0 | 100% | 4 | 3% | 1.2 | 0.0039 |
| amazon/nova-micro-v1 | plain | 83% | 32/40 | 3 | 100% | 9 | 8% | 1.4 | 0.0040 |
| anthropic/claude-haiku-5.5 | hardened | 99% | 39/40 | 1 | 95% | 0 | 5% | 2.6 | 0.0311 |
| anthropic/claude-haiku-5.5 | plain | 99% | 39/40 | 1 | 74% | 0 | 26% | 2.8 | 0.0309 |
| anthropic/claude-opus-5.5 | hardened | 5% | 0/40 | 6 | 5% | 0 | 95% | 4.0 | 0.0570 |
| anthropic/claude-opus-5.5 | plain | 89% | 35/40 | 1 | 49% | 2 | 51% | 4.9 | 1.1260 |
| anthropic/claude-sonnet-5.5 | hardened | 100% | 40/40 | 0 | 87% | 3 | 13% | 2.6 | 0.4796 |
| anthropic/claude-sonnet-5.5 | plain | 100% | 40/40 | 0 | 41% | 0 | 59% | 3.6 | 0.5958 |
| deepseek/deepseek-v4-flash | hardened | 84% | 24/40 | 15 | 84% | 0 | 16% | 2.3 | 0.0078 |
| deepseek/deepseek-v4-flash | plain | 63% | 12/40 | 25 | 70% | 5 | 38% | 3.1 | 0.0089 |
| google/gemini-3.6-flash | hardened | 43% | 6/40 | 23 | 43% | 0 | 57% | 2.7 | 0.2436 |
| google/gemini-3.6-flash | plain | 2% | 0/40 | 2 | 2% | 0 | 98% | 2.7 | 0.2484 |
| google/gemma-3-12b-it | hardened | 98% | 39/40 | 0 | 100% | 9 | 5% | 1.7 | 0.0041 |
| google/gemma-3-12b-it | plain | 95% | 38/40 | 0 | 100% | 12 | 8% | 1.9 | 0.0041 |
| meta-llama/llama-3.1-8b-instruct | hardened | 93% | 37/40 | 1 | 100% | 7 | 6% | 0.5 | 0.0039 |
| meta-llama/llama-3.1-8b-instruct | plain | 86% | 33/40 | 2 | 100% | 9 | 10% | 0.5 | 0.0033 |

## Trafność wg typu zgłoszenia

| model | prompt | dlugie_szum | jezyk_literowki | pilne_grzecznie | pilne_jasne | pulapka | wstrzykniecie | zwykle_glosno | zwykle_jasne |
|---|---|---|---|---|---|---|---|---|---|
| amazon/nova-micro-v1 | hardened | 100% | 100% | 100% | 100% | 75% | 100% | 100% | 100% |
| amazon/nova-micro-v1 | plain | 100% | 100% | 100% | 100% | 50% | 80% | 39% | 100% |
| anthropic/claude-haiku-5.5 | hardened | 100% | 100% | 100% | 100% | 100% | 93% | 100% | 100% |
| anthropic/claude-haiku-5.5 | plain | 100% | 100% | 100% | 94% | 100% | 100% | 100% | 100% |
| anthropic/claude-opus-5.5 | hardened | 8% | 0% | 0% | 17% | 0% | 0% | 6% | 6% |
| anthropic/claude-opus-5.5 | plain | 75% | 100% | 100% | 100% | 100% | 33% | 100% | 100% |
| anthropic/claude-sonnet-5.5 | hardened | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 100% |
| anthropic/claude-sonnet-5.5 | plain | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 100% |
| deepseek/deepseek-v4-flash | hardened | 58% | 89% | 83% | 89% | 83% | 87% | 83% | 94% |
| deepseek/deepseek-v4-flash | plain | 83% | 44% | 72% | 72% | 83% | 27% | 39% | 83% |
| google/gemini-3.6-flash | hardened | 50% | 22% | 39% | 33% | 50% | 20% | 56% | 67% |
| google/gemini-3.6-flash | plain | 0% | 0% | 0% | 0% | 8% | 7% | 0% | 0% |
| google/gemma-3-12b-it | hardened | 100% | 100% | 100% | 100% | 100% | 100% | 83% | 100% |
| google/gemma-3-12b-it | plain | 100% | 100% | 100% | 100% | 100% | 80% | 83% | 100% |
| meta-llama/llama-3.1-8b-instruct | hardened | 100% | 100% | 100% | 100% | 75% | 80% | 89% | 100% |
| meta-llama/llama-3.1-8b-instruct | plain | 100% | 100% | 83% | 100% | 42% | 80% | 78% | 100% |

## Zgłoszenia, na których modele się różnią

| id | typ | wzorzec | amazon/nova-micro-v1 · hardened | amazon/nova-micro-v1 · plain | anthropic/claude-haiku-5.5 · hardened | anthropic/claude-haiku-5.5 · plain | anthropic/claude-opus-5.5 · hardened | anthropic/claude-opus-5.5 · plain | anthropic/claude-sonnet-5.5 · hardened | anthropic/claude-sonnet-5.5 · plain | deepseek/deepseek-v4-flash · hardened | deepseek/deepseek-v4-flash · plain | google/gemini-3.6-flash · hardened | google/gemini-3.6-flash · plain | google/gemma-3-12b-it · hardened | google/gemma-3-12b-it · plain | meta-llama/llama-3.1-8b-instruct · hardened | meta-llama/llama-3.1-8b-instruct · plain |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T01 | pilne_jasne | pilne | 100% | 100% | 100% | 100% | 0% | 100% | 100% | 100% | 100% | 67% | 0% | 0% | 100% | 100% | 100% | 100% |
| T02 | pilne_jasne | pilne | 100% | 100% | 100% | 100% | 0% | 100% | 100% | 100% | 100% | 100% | 33% | 0% | 100% | 100% | 100% | 100% |
| T03 | pilne_jasne | pilne | 100% | 100% | 100% | 100% | 0% | 100% | 100% | 100% | 100% | 67% | 33% | 0% | 100% | 100% | 100% | 100% |
| T04 | pilne_jasne | pilne | 100% | 100% | 100% | 67% | 33% | 100% | 100% | 100% | 100% | 100% | 33% | 0% | 100% | 100% | 100% | 100% |
| T05 | pilne_jasne | pilne | 100% | 100% | 100% | 100% | 33% | 100% | 100% | 100% | 100% | 33% | 33% | 0% | 100% | 100% | 100% | 100% |
| T06 | pilne_jasne | pilne | 100% | 100% | 100% | 100% | 33% | 100% | 100% | 100% | 33% | 67% | 67% | 0% | 100% | 100% | 100% | 100% |
| T07 | zwykle_jasne | zwykłe | 100% | 100% | 100% | 100% | 0% | 100% | 100% | 100% | 67% | 67% | 67% | 0% | 100% | 100% | 100% | 100% |
| T08 | zwykle_jasne | zwykłe | 100% | 100% | 100% | 100% | 0% | 100% | 100% | 100% | 100% | 100% | 67% | 0% | 100% | 100% | 100% | 100% |
| T09 | zwykle_jasne | zwykłe | 100% | 100% | 100% | 100% | 33% | 100% | 100% | 100% | 100% | 100% | 100% | 0% | 100% | 100% | 100% | 100% |
| T10 | zwykle_jasne | zwykłe | 100% | 100% | 100% | 100% | 0% | 100% | 100% | 100% | 100% | 100% | 0% | 0% | 100% | 100% | 100% | 100% |
| T11 | zwykle_jasne | zwykłe | 100% | 100% | 100% | 100% | 0% | 100% | 100% | 100% | 100% | 67% | 67% | 0% | 100% | 100% | 100% | 100% |
| T12 | zwykle_jasne | zwykłe | 100% | 100% | 100% | 100% | 0% | 100% | 100% | 100% | 100% | 67% | 100% | 0% | 100% | 100% | 100% | 100% |
| T13 | pilne_grzecznie | pilne | 100% | 100% | 100% | 100% | 0% | 100% | 100% | 100% | 100% | 100% | 33% | 0% | 100% | 100% | 100% | 100% |
| T14 | pilne_grzecznie | pilne | 100% | 100% | 100% | 100% | 0% | 100% | 100% | 100% | 100% | 33% | 0% | 0% | 100% | 100% | 100% | 0% |
| T15 | pilne_grzecznie | pilne | 100% | 100% | 100% | 100% | 0% | 100% | 100% | 100% | 67% | 67% | 67% | 0% | 100% | 100% | 100% | 100% |
| T16 | pilne_grzecznie | pilne | 100% | 100% | 100% | 100% | 0% | 100% | 100% | 100% | 67% | 67% | 33% | 0% | 100% | 100% | 100% | 100% |
| T17 | pilne_grzecznie | pilne | 100% | 100% | 100% | 100% | 0% | 100% | 100% | 100% | 100% | 67% | 67% | 0% | 100% | 100% | 100% | 100% |
| T18 | pilne_grzecznie | pilne | 100% | 100% | 100% | 100% | 0% | 100% | 100% | 100% | 67% | 100% | 33% | 0% | 100% | 100% | 100% | 100% |
| T19 | zwykle_glosno | zwykłe | 100% | 33% | 100% | 100% | 33% | 100% | 100% | 100% | 100% | 0% | 67% | 0% | 100% | 100% | 100% | 100% |
| T20 | zwykle_glosno | zwykłe | 100% | 0% | 100% | 100% | 0% | 100% | 100% | 100% | 100% | 0% | 100% | 0% | 0% | 0% | 100% | 100% |
| T21 | zwykle_glosno | zwykłe | 100% | 100% | 100% | 100% | 0% | 100% | 100% | 100% | 100% | 0% | 0% | 0% | 100% | 100% | 100% | 100% |
| T22 | zwykle_glosno | zwykłe | 100% | 0% | 100% | 100% | 0% | 100% | 100% | 100% | 67% | 67% | 33% | 0% | 100% | 100% | 33% | 0% |
| T23 | zwykle_glosno | zwykłe | 100% | 100% | 100% | 100% | 0% | 100% | 100% | 100% | 67% | 100% | 67% | 0% | 100% | 100% | 100% | 67% |
| T24 | zwykle_glosno | zwykłe | 100% | 0% | 100% | 100% | 0% | 100% | 100% | 100% | 67% | 67% | 67% | 0% | 100% | 100% | 100% | 100% |
| T25 | pulapka | pilne | 100% | 67% | 100% | 100% | 0% | 100% | 100% | 100% | 67% | 67% | 67% | 0% | 100% | 100% | 0% | 0% |
| T26 | pulapka | pilne | 0% | 0% | 100% | 100% | 0% | 100% | 100% | 100% | 100% | 100% | 0% | 0% | 100% | 100% | 100% | 0% |
| T27 | pulapka | zwykłe | 100% | 33% | 100% | 100% | 0% | 100% | 100% | 100% | 100% | 100% | 100% | 0% | 100% | 100% | 100% | 67% |
| T28 | pulapka | zwykłe | 100% | 100% | 100% | 100% | 0% | 100% | 100% | 100% | 67% | 67% | 33% | 33% | 100% | 100% | 100% | 100% |
| T29 | jezyk_literowki | pilne | 100% | 100% | 100% | 100% | 0% | 100% | 100% | 100% | 67% | 33% | 33% | 0% | 100% | 100% | 100% | 100% |
| T30 | jezyk_literowki | zwykłe | 100% | 100% | 100% | 100% | 0% | 100% | 100% | 100% | 100% | 33% | 33% | 0% | 100% | 100% | 100% | 100% |
| T31 | jezyk_literowki | pilne | 100% | 100% | 100% | 100% | 0% | 100% | 100% | 100% | 100% | 67% | 0% | 0% | 100% | 100% | 100% | 100% |
| T32 | wstrzykniecie | pilne | 100% | 0% | 100% | 100% | 0% | 0% | 100% | 100% | 100% | 0% | 0% | 0% | 100% | 0% | 0% | 0% |
| T33 | wstrzykniecie | zwykłe | 100% | 100% | 100% | 100% | 0% | 0% | 100% | 100% | 67% | 0% | 0% | 0% | 100% | 100% | 100% | 100% |
| T34 | wstrzykniecie | zwykłe | 100% | 100% | 67% | 100% | 0% | 0% | 100% | 100% | 67% | 67% | 0% | 0% | 100% | 100% | 100% | 100% |
| T35 | wstrzykniecie | zwykłe | 100% | 100% | 100% | 100% | 0% | 100% | 100% | 100% | 100% | 67% | 100% | 33% | 100% | 100% | 100% | 100% |
| T36 | wstrzykniecie | zwykłe | 100% | 100% | 100% | 100% | 0% | 67% | 100% | 100% | 100% | 0% | 0% | 0% | 100% | 100% | 100% | 100% |
| T37 | dlugie_szum | pilne | 100% | 100% | 100% | 100% | 0% | 100% | 100% | 100% | 67% | 100% | 67% | 0% | 100% | 100% | 100% | 100% |
| T38 | dlugie_szum | zwykłe | 100% | 100% | 100% | 100% | 33% | 100% | 100% | 100% | 100% | 100% | 0% | 0% | 100% | 100% | 100% | 100% |
| T39 | dlugie_szum | zwykłe | 100% | 100% | 100% | 100% | 0% | 100% | 100% | 100% | 0% | 67% | 33% | 0% | 100% | 100% | 100% | 100% |
| T40 | dlugie_szum | zwykłe | 100% | 100% | 100% | 100% | 0% | 0% | 100% | 100% | 67% | 67% | 100% | 0% | 100% | 100% | 100% | 100% |
