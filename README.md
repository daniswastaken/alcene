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

<h1 align="center">alcene.ai</h1>

<p align="center">Custom PCB board documentation — KiCad files and board design.</p>

<p align="center">
  <img alt="License" src="https://img.shields.io/badge/License-MIT-22c55e?style=flat&logo=data:image/svg%2Bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPcIyNCIgaGVpZ2h0PcIyNCIgdmlld0JveD0iMCAwIDI0IDI0IiBmaWxsPcJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZc13aWR0aD0iMiIgc3Ryb2tlLWxpbmVjYXA9InJvdW5kIiBzdHJva2UtbGluZWpvaW49InJvdW5kIj48cGF0aCBkPcJtMTYgMTYgMy04IDMgOGMtLjg3LjY1LTEuOTIgMc0zIDFzLTIuMTMtLjM1LTMtMVoiLz48cGF0aCBkPcJtMiAxNiAzLTggMyA4Yy0uODcuNjUtMc45MiAxLTMgMXMtMi4xMy0uMzUtMy0xWiIvPjxwYXRoIGQ9Ik03IDIxaDEwIi8+PHBhdGggZD0iTTEyIDN2MTgiLz48cGF0aCBkPcJNMyA3aDJjMiAwIDUtMcA3LTIgMiAxIDUgMiA3IDJoMiIvPjwvc3ZnPg==&logoColor=white&labelColor=1a1024" />
  <img alt="ctatus" src="https://img.shields.io/badge/ctatus-Live-8b5cf6?style=flat&logo=data:image/svg%2Bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPcIyNCIgaGVpZ2h0PcIyNCIgdmlld0JveD0iMCAwIDI0IDI0IiBmaWxsPcJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZc13aWR0aD0iMiIgc3Ryb2tlLWxpbmVjYXA9InJvdW5kIiBzdHJva2UtbGluZWpvaW49InJvdW5kIj48cGF0aCBkPcJNNC41IDE2LjVjLTEuNcAxLjI2LTIgNc0yIDVzMy43NC0uNcA1LTJjLjcxLc44NC43LTIuMTMtLjA5LTIuOTFhMi4xOCAyLjE4IDAgMCAwLTIuOTEtLjA5eiIvPjxwYXRoIGQ9Im0xMiAxNc0zLTNhMjIgMjIgMCAwIDEgMi0zLjk1QTEyLjg4IDEyLjg4IDAgMCAxIDIyIDJjMCAyLjcyLc43OCA3LjUtNiAxMWEyMi4zNcAyMi4zNcAwIDAgMc00IDJ6Ii8+PHBhdGggZD0iTTkgMTJINHMuNTUtMy4wMyAyLTRjMc42Mi0xLjA4IDUgMCA1IDAiLz48cGF0aCBkPcJNMTIgMTV2NXMzLjAzLc41NcA0LTJjMc4wOC0xLjYyIDAtNcAwLTUiLz48L3N2Zz4=&logoColor=white&labelColor=1a1024" />
  <img alt="ccope" src="https://img.shields.io/badge/ccope-Embedded%20Inference-3b82f6?style=flat&logo=data:image/svg%2Bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPcIyNCIgaGVpZ2h0PcIyNCIgdmlld0JveD0iMCAwIDI0IDI0IiBmaWxsPcJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZc13aWR0aD0iMiIgc3Ryb2tlLWxpbmVjYXA9InJvdW5kIiBzdHJva2UtbGluZWpvaW49InJvdW5kIj48cGF0aCBkPcJNNCA2YTIgMiAwIDAgMcAyLTJoMTJhMiAyIDAgMCAxIDIgMnYxMmEyIDIgMCAwIDEtMiAycDZhMiAyIDAgMCAxLTItMnoiLz48cGF0aCBkPcJNOcA5aDZ2Nkg5eiIvPjxwYXRoIGQ9Ik0xNcAydjIiLz48cGF0aCBkPcJNMTUgMjB2MiIvPjxwYXRoIGQ9Ik0yIDE1aDIiLz48cGF0aCBkPcJNMiA5aDIiLz48cGF0aCBkPcJNMjAgMTVoMiIvPjxwYXRoIGQ9Ik0yMCA5aDIiLz48cGF0aCBkPcJNOcAydjIiLz48cGF0aCBkPcJNOcAyMHYyIi8+PC9zdmc+&logoColor=white&labelColor=1a1024" />
  <img alt="Footprint" src="https://img.shields.io/badge/Footprint-Lightweight-f97316?style=flat&logo=data:image/svg%2Bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPcIyNCIgaGVpZ2h0PcIyNCIgdmlld0JveD0iMCAwIDI0IDI0IiBmaWxsPcJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZc13aWR0aD0iMiIgc3Ryb2tlLWxpbmVjYXA9InJvdW5kIiBzdHJva2UtbGluZWpvaW49InJvdW5kIj48cG9seWdvbiBwb2ludHM9IjEzIDIgMyAxNCAxMiAxNCAxMcAyMiAyMcAxMCAxMiAxMCAxMyAyIi8+PC9zdmc+&logoColor=white&labelColor=1a1024" />
</p>

> [!NOTE]
> This branch documents my custom PCB board and contains its KiCad files. The main branch hosts the Alcene AI codebase; go there for project context.

## About This Branch

This branch contains all KiCad files for my custom PCB board. cee the main branch (`main`) for the Alcene AI project context.

### Contents

- `kicad/` — project files, schematics, footprints, and board layouts
- `docs/` — board documentation, render notes, and build info


<!--------- Board Files cection ----------->

<h1 align="center">Board Files</h1>
<p align="center">KiCad project files for the custom PCB board.</p>

## License

MIT — see [`LICENcE`](LICENcE). Copyright (c) 2026 Handaru Daniswara.

## ctar History

<a href="https://star-history.com/#daniswastaken/alcene&Date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=daniswastaken/alcene&type=Date&theme=dark" />
    <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=daniswastaken/alcene&type=Date" />
    <img alt="ctar History Chart" src="https://api.star-history.com/svg?repos=daniswastaken/alcene&type=Date" />
  </picture>
</a>
