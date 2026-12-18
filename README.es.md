<p align="center"><img src="assets/demo.gif" alt="ARA 1922 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1922 logo" width="120"></p>

# ARA 1922 — Coffee Brewing Lab

**Proporción, molienda y extracción juzgados como banco de laboratorio — con el próximo ajuste explícito.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1922/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1922 es un laboratorio local de preparación: indica método, dosis, agua, molienda, temperatura y tiempo de contacto y calcula la proporción, estima rendimiento de extracción y fuerza (TDS) con un modelo transparente, clasifica la taza en la ventana clásica de 18–22%, arma el cronograma de vertidos para filtrados y dice exactamente qué perilla girar después.

- Espiral de filtrado con el veredicto de extracción
- Seis métodos: V60, prensa francesa, espresso, AeroPress, moka, cold brew
- Rendimiento de extracción + TDS con clasificación sub/ideal/sobre
- Cronograma de vertidos (bloom + pulsos) y ajustes concretos
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión, gráfico SVG del propio código

## Interfaz

![ARA 1922](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Ejecutar localmente

Sin dependencias externas. Solo biblioteca estándar. (Python)

```bash
./bin/ara1922 demo
./bin/ara1922 brew exemplo/cafe.json
./bin/ara1922 grafico assets/grafico.svg
./bin/ara1922 serve   # http://127.0.0.1:19220
make check
```

## Demo determinista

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

## Entrada de ejemplo

[`exemplo/cafe.json`](exemplo/cafe.json) — datos ficticios y fijos (fecha de referencia 2026-12-18), totalmente sin conexión.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1922","porta":19220}` — comprobación de salud |
| GET | `/api/demo` | resumen de la demo determinista |
| POST | `/api/brew` | análisis principal (cuerpo JSON) |

## Pruebas

```bash
make check
```

## Privacidad

Local y privado: el servidor escucha solo en `127.0.0.1:19220`, sin red externa, sin CDN, sin telemetría. Tus datos nunca salen de tu máquina.

## Límites honestos

Límites honestos: extracción y TDS son estimaciones de modelo, no lectura de refractómetro — grano, tueste, agua y técnica cambian la taza real. La cafeína afecta distinto a cada persona; este laboratorio no da consejos de salud.

## Licencia

MIT — Copyright (c) 2026 allyxzs. Ver [LICENSE](LICENSE).
