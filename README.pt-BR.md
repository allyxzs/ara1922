<p align="center"><img src="assets/demo.gif" alt="ARA 1922 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1922 logo" width="120"></p>

# ARA 1922 — Coffee Brewing Lab

**Proporção, moagem e extração julgados como bancada de laboratório — com o próximo ajuste explícito.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1922/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1922 é um laboratório local de preparo: informe método, dose, água, moagem, temperatura e tempo de contato e ele calcula a proporção, estima rendimento de extração e força (TDS) com um modelo transparente, classifica a xícara na janela clássica de 18–22%, monta o cronograma de despejos para coados e diz exatamente qual botão girar em seguida.

- Espiral de coado com o veredito da extração
- Seis métodos: V60, prensa francesa, espresso, AeroPress, moka, cold brew
- Rendimento de extração + TDS com classificação sub/ideal/sobre
- Cronograma de despejos (bloom + pulsos) e ajustes concretos
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline, gráfico SVG do próprio código

## Interface

![ARA 1922](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Rodar localmente

Sem dependências externas. Só biblioteca padrão. (Python)

```bash
./bin/ara1922 demo
./bin/ara1922 brew exemplo/cafe.json
./bin/ara1922 grafico assets/grafico.svg
./bin/ara1922 serve   # http://127.0.0.1:19220
make check
```

## Demo determinística

```text
ARA 1922 — Coffee Brewing Lab (demo, 2026-12-18)
v60 · 20 g / 320 ml · ratio 1:16.0 (target 1:16) · grind medium-fine · 93 C · 180 s
extraction 20.0% · TDS 1.43% · beverage 280 ml · verdict ideal
    0 s  bloom  +50 ml (to 50 ml)
   45 s  pour   +90 ml (to 140 ml)
   90 s  pour   +90 ml (to 230 ml)
  135 s  pour   +90 ml (to 320 ml)
adjust: recipe is in the window — change one variable at a time
```

## Entrada de exemplo

[`exemplo/cafe.json`](exemplo/cafe.json) — dados fictícios e fixos (data de referência 2026-12-18), totalmente offline.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1922","porta":19220}` — verificação de saúde |
| GET | `/api/demo` | resumo da demo determinística |
| POST | `/api/brew` | análise principal (corpo JSON) |

## Testes

```bash
make check
```

## Privacidade

Local e privado: o servidor escuta só em `127.0.0.1:19220`, sem rede externa, sem CDN, sem telemetria. Seus dados nunca saem da sua máquina.

## Limites honestos

Limites honestos: extração e TDS são estimativas de modelo, não leitura de refratômetro — grão, torra, água e técnica mudam a xícara real. Cafeína afeta cada pessoa de um jeito; este laboratório não dá conselho de saúde.

## Licença

MIT — Copyright (c) 2026 allyxzs. Veja [LICENSE](LICENSE).
