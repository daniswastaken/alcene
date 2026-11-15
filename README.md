<picture>
  <source
    width="100%"
    srcset="./docs/banner.avif"
    media="(prefers-color-scheme: dark)"
  />
  <source
    width="100%"
    srcset="./docs/banner.avif"
    media="(prefers-color-scheme: light), (prefers-color-scheme: no-preference)"
  />
  <img width="100%" src="./docs/banner.avif" alt="alcene.ai banner" />
</picture>

<h1 align="center">alcene.ai — Spark</h1>

<p align="center">Alcene Spark custom PCB board documentation — KiCad files, schematics, and board design.</p>

<p align="center">
  <img alt="License" src="https://img.shields.io/badge/License-MIT-22c55e?style=flat&logo=data:image/svg%2Bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIyNCIgaGVpZ2h0PSIyNCIgdmlld0JveD0iMCAwIDI0IDI0IiBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS13aWR0aD0iMiIgc3Ryb2tlLWxpbmVjYXA9InJvdW5kIiBzdHJva2UtbGluZWpvaW49InJvdW5kIj48cGF0aCBkPSJtMTYgMTYgMy04IDMgOGMtLjg3LjY1LTEuOTIgMS0zIDFzLTIuMTMtLjM1LTMtMVoiLz48cGF0aCBkPSJtMiAxNiAzLTggMyA4Yy0uODcuNjUtMS45MiAxLTMgMXMtMi4xMy0uMzUtMy0xWiIvPjxwYXRoIGQ9Ik03IDIxaDEwIi8+PHBhdGggZD0iTTEyIDN2MTgiLz48cGF0aCBkPSJNMyA3aDJjMiAwIDUtMSA3LTIgMiAxIDUgMiA3IDJoMiIvPjwvc3ZnPg==&logoColor=white&labelColor=1a1024" />
  <img alt="Status" src="https://img.shields.io/badge/Status-Live-8b5cf6?style=flat&logo=data:image/svg%2Bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIyNCIgaGVpZ2h0PSIyNCIgdmlld0JveD0iMCAwIDI0IDI0IiBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS13aWR0aD0iMiIgc3Ryb2tlLWxpbmVjYXA9InJvdW5kIiBzdHJva2UtbGluZWpvaW49InJvdW5kIj48cGF0aCBkPSJNNC41IDE2LjVjLTEuNSAxLjI2LTIgNS0yIDVzMy43NC0uNSA1LTJjLjcxLS44NC43LTIuMTMtLjA5LTIuOTFhMi4xOCAyLjE4IDAgMCAwLTIuOTEtLjA5eiIvPjxwYXRoIGQ9Im0xMiAxNS0zLTNhMjIgMjIgMCAwIDEgMi0zLjk1QTEyLjg4IDEyLjg4IDAgMCAxIDIyIDJjMCAyLjcyLS43OCA3LjUtNiAxMWEyMi4zNSAyMi4zNSAwIDAgMS00IDJ6Ii8+PHBhdGggZD0iTTkgMTJINHMuNTUtMy4wMyAyLTRjMS42Mi0xLjA4IDUgMCA1IDAiLz48cGF0aCBkPSJNMTIgMTV2NXMzLjAzLS41NSA0LTJjMS4wOC0xLjYyIDAtNSAwLTUiLz48L3N2Zz4=&logoColor=white&labelColor=1a1024" />
  <img alt="Scope" src="https://img.shields.io/badge/Scope-Embedded%20Inference-3b82f6?style=flat&logo=data:image/svg%2Bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIyNCIgaGVpZ2h0PSIyNCIgdmlld0JveD0iMCAwIDI0IDI0IiBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS13aWR0aD0iMiIgc3Ryb2tlLWxpbmVjYXA9InJvdW5kIiBzdHJva2UtbGluZWpvaW49InJvdW5kIj48cGF0aCBkPSJNNCA2YTIgMiAwIDAgMSAyLTJoMTJhMiAyIDAgMCAxIDIgMnYxMmEyIDIgMCAwIDEtMiAySDZhMiAyIDAgMCAxLTItMnoiLz48cGF0aCBkPSJNOSA5aDZ2Nkg5eiIvPjxwYXRoIGQ9Ik0xNSAydjIiLz48cGF0aCBkPSJNMTUgMjB2MiIvPjxwYXRoIGQ9Ik0yIDE1aDIiLz48cGF0aCBkPSJNMiA5aDIiLz48cGF0aCBkPSJNMjAgMTVoMiIvPjxwYXRoIGQ9Ik0yMCA5aDIiLz48cGF0aCBkPSJNOSAydjIiLz48cGF0aCBkPSJNOSAyMHYyIi8+PC9zdmc+&logoColor=white&labelColor=1a1024" />
  <img alt="Footprint" src="https://img.shields.io/badge/Footprint-Lightweight-f97316?style=flat&logo=data:image/svg%2Bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIyNCIgaGVpZ2h0PSIyNCIgdmlld0JveD0iMCAwIDI0IDI0IiBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS13aWR0aD0iMiIgc3Ryb2tlLWxpbmVjYXA9InJvdW5kIiBzdHJva2UtbGluZWpvaW49InJvdW5kIj48cG9seWdvbiBwb2ludHM9IjEzIDIgMyAxNCAxMiAxNCAxMSAyMiAyMSAxMCAxMiAxMCAxMyAyIi8+PC9zdmc+&logoColor=white&labelColor=1a1024" />
</p>

> [!NOTE]
> This branch (`board/spark`) documents the **Alcene Spark** custom PCB board and contains its KiCad files. The `main` branch hosts the Alcene AI codebase; go there for project context.

## About This Branch

This branch contains all KiCad files for the **Alcene Spark** custom PCB board. See the main branch (`main`) for the Alcene AI project context.

### Contents

- `alcene-spark.kicad_pro`, `alcene-spark.kicad_sch`, `alcene-spark.kicad_pcb` — KiCad project, schematic, and PCB layout
- `alcene-spark.pretty/` — custom footprints
- `alcene-spark_BOM.csv` — Bill of Materials
- `alcene-spark.svg` — schematic export
- `docs/` — board documentation and banner assets


<!--------- Board Files Section ----------->

<h1 align="center">Board Files</h1>
<p align="center">KiCad project files for the Alcene Spark PCB board.</p>

### 3D Previews

#### Isometric
![Alcene Spark Isometric](./docs/pcb-iso.png)

| Top | Bottom |
| :---: | :---: |
| ![Top](./docs/pcb-top.png) | ![Bottom](./docs/pcb-bottom.png) |

| Front | Back |
| :---: | :---: |
| ![Front](./docs/pcb-front.png) | ![Back](./docs/pcb-back.png) |

| Left | Right |
| :---: | :---: |
| ![Left](./docs/pcb-left.png) | ![Right](./docs/pcb-right.png) |

### Hardware Notes

- **TFT `J1` Jumper (Required for 3.3V operation):** When using a 2.8" ILI9341/XPT2046 TFT module on `J2`, solder-bridge the **`J1`** jumper on the back of the display module so `VCC` bypasses the display's onboard 5V-to-3.3V LDO. The `+3V3_TFT` rail supplies regulated `3.3 V` directly from `U5` (`AP2112K-3.3`).
- **`J5` External `3V3` Header Limit:** Both `+3V3` (ESP32-S3 + CH340C) and `+3V3_TFT` (TFT display + backlight) use independent `600 mA` `AP2112K-3.3` LDOs (`U2` and `U5`). When powering external circuitry from `3V3` on header `J5`, keep continuous external load within `~200 mA` so `U2` retains sufficient current margin alongside ESP32-S3 Wi-Fi/BLE TX bursts.
- **USB Flashing:** `J1` (USB-C) connects through `CH340C` (`U3`) to UART0 (`U0TXD`/`U0RXD`) with automatic `DTR`/`RTS` auto-reset (`Q1`/`Q2`). Native USB (`IO19`/`IO20`) is available on `TP1`/`TP2` test pads.

## License

MIT — see [`LICENSE`](LICENSE). Copyright (c) 2026 Handaru Daniswara.

## Star History

<a href="https://star-history.com/#daniswastaken/alcene&Date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=daniswastaken/alcene&type=Date&theme=dark" />
    <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=daniswastaken/alcene&type=Date" />
    <img alt="Star History Chart" src="https://api.star-history.com/svg?repos=daniswastaken/alcene&type=Date" />
  </picture>
</a>
