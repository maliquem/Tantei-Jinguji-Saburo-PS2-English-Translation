# Tantei Jinguji Saburo (PS2) — English Translation

English fan-translation scripts and **`.xdelta` patches** (distributed via [Releases](../../releases)) for the two PlayStation 2 entries in the *Tantei Jinguji Saburo* (*Jake Hunter*) noir detective series, built and managed with **[GameTrans](https://github.com/maliquem/gametrans)**.

> **AI Translation Notice:** These translations were produced with AI under human creative direction (style rules, character voices, locked glossary, and review passes), without a line-by-line human translator check against the original Japanese. Bug reports, screenshots, and phrasing suggestions are welcome via Issues.

> **Copyright Notice:** This repository contains **translation text files and patch metadata only**. No copyrighted ROMs, ISOs, game assets, audio, video, or extracted raw scripts are included. You must supply your own legally dumped Japanese PlayStation 2 discs.

---

## Games Covered

| # | English Title | Japanese Title | Serial | Release | Patch Version |
| :-: | :--- | :--- | :--- | :-: | :-: |
| 1 | **Innocent Black** | 探偵 神宮寺三郎 Innocent Black | `SLPM-65173` | 2002 | **1.1.0** |
| 2 | **Kind of Blue** | 探偵 神宮寺三郎 Kind of Blue | `SLPM-65576` | 2004 | **1.1.0** |

Download the `.xdelta` patches from the **[Releases](../../releases)** page.

---

## Screenshots (v1.1.0)

### Innocent Black (`SLPM-65173`)
<p>
  <img src="images/capas/innocent_black.png" alt="Innocent Black Cover" width="180" />
  <img src="images/fotos/1_black_1_title.png" alt="Innocent Black Title" width="260" />
  <img src="images/fotos/1_black_2.png" alt="Innocent Black Dialogue 1" width="260" />
  <img src="images/fotos/1_black_3.png" alt="Innocent Black Dialogue 2" width="260" />
  <img src="images/fotos/1_black_4.png" alt="Innocent Black FMV Subtitle" width="260" />
</p>

### Kind of Blue (`SLPM-65576`)
<p>
  <img src="images/capas/kind_of_blue.png" alt="Kind of Blue Cover" width="180" />
  <img src="images/fotos/2_blue_1_title.png" alt="Kind of Blue Title" width="260" />
  <img src="images/fotos/2_blue_2.png" alt="Kind of Blue Dialogue 1" width="260" />
  <img src="images/fotos/2_blue_3.png" alt="Kind of Blue Dialogue 2" width="260" />
  <img src="images/fotos/2_blue_4.png" alt="Kind of Blue Dialogue 3" width="260" />
</p>

---

## What Is Translated

- **Dialogue & narration**, menus, choices, character profiles, notebook entries, maps, signs, settings, and save screens across both games
- **In-game graphics** redrawn in English (title screens, interface buttons, maps, web pages, clues, and notices)
- **FMV videos**:
  - **Innocent Black**: English subtitles (Noto Sans) across all 26 spoken FMVs (347 lines), plus translated on-screen text/captions
  - **Kind of Blue**: English subtitles across all 23 spoken FMVs, plus translated on-screen text, logo, fiction notice, series title cards, TV captions, and credits (27 modified movies total)
- **Spoken audio-only tracks (cassette tapes, wiretaps, voiced scenes & bonus audio dramas)**:
  - **Innocent Black**: native timed English subtitles rendered directly in the PS2 dialogue box across all 24 previously unsubtitled spoken `STMV/*.STM` tracks (248 lines, including the cassette tapes in `S14_007`, wiretap recordings in `S22_172`, voiced dramatic clips, and both unlockable bonus audio dramas *"Elevator"* and *"Excellent Diet Belt"*), with instant crisp-white rendering, frame-accurate sync, and full skip support on bonus tracks
  - **Kind of Blue**: fully audited across `STM/`, `STM2/`, and `VOICE.DAT` — no unsubtitled spoken cassette tapes exist (answering-machine messages already have native timed subtitles translated to English)
- **Custom English typography** using **Noto Serif** with proportional spacing and DTE-style glyph grouping so English dialogue fits naturally inside the original PS2 text boxes

Original Japanese voice acting is preserved. Background street signs and decorative posters remain in Japanese.

---

## Built with GameTrans

This project was orchestrated, tracked, audited, and linted with **[GameTrans](https://github.com/maliquem/gametrans)** — a pure-Rust local game localization companion that manages series Bibles, locked glossaries, multi-pass scene workflows, FMV alignment, and automated quality checks:

1. **Format decoding & font reconstruction** — Both PS2 games store LZSS-compressed script chunks (`SCR*/Sxx.DAT` and `SPR/*.DAT`) with per-chunk bitmap font tables (`TIM2`). All glyphs were mapped back to readable Japanese before translation began.
2. **Series Bible & Locked Glossary** — Shared continuity with the [PS1 translation trilogy](https://github.com/maliquem/Tantei-Jinguji-Saburo-PS1-English-Translation), covering character voices, modes of address, and locked terminology (e.g., *Saburo Jinguji*, *Youko Misono*, *Kumano*, *Kisae Oota*).
3. **Three-pass scene translation** (per full scene, never isolated lines):
   - **Pass 1 (`passo1`) — Analysis:** speakers, implied context, subtext, and tone
   - **Pass 2 (`passo2`) — Translation:** natural English adhering to the Bible, glossary, and pixel/line limits
   - **Pass 3 (`passo3`) — Audit:** independent verification against the Japanese source
4. **Cross-scene review & FMV audit** — Voice consistency passes, GameTrans automated lint checks, and full FMV audio verification (Whisper `large-v3` + manual audio checks + frame-by-frame subtitle QA).

---

## Repository Contents

Only translation data and series documentation are stored in Git:

```text
_series/
  biblia_serie.md         # Series-level style & continuity guide
  glossario_serie.md      # Shared series glossary
black/traducao/           # Innocent Black (SLPM-65173) — scene passes, fixed strings, names, videos, vozes_stm.json
blue/traducao/            # Kind of Blue (SLPM-65576) — scene passes, fixed strings, names, videos
CHANGELOG.md              # Version history
```

Binary `.xdelta` patches are attached exclusively to **[Releases](../../releases)**.

---

## How to Apply the Patches

1. Dump your Japanese PS2 disc as an **`.iso`** image.
2. Verify that the **SHA-1** of your source `.iso` matches the table below.
3. Apply the `.xdelta` file using **Delta Patcher** or **`xdelta3`**:
   ```bash
   xdelta3 -d -B 1073741824 -s "original.iso" "patch.xdelta" "patched.iso"
   ```
4. Verify the **SHA-1** of the resulting `.iso` matches the patched hash below.
5. Open the patched `.iso` in **PCSX2** (or your preferred PS2 setup).

### SHA-1 Checksums (Original → Patched)

| Game | Original `.iso` SHA-1 | Patched `.iso` SHA-1 | Patch File | Patch SHA-1 |
| :--- | :--- | :--- | :--- | :--- |
| **Innocent Black** (`SLPM-65173`) | `4357501082fe6b942adbb242a685fae80c674ef9` | `324253147e1e47b4394926bd96cc40c0fdaaf352` | `Innocent Black (English) 1.1.0.xdelta` | `9ff3f5caaac305e5813ce6fb78b2e50cdd32200c` |
| **Kind of Blue** (`SLPM-65576`) | `8f9b959292f8524faade42a968df377dcd358a3f` | `d7255ecd549f993c73fcf836d13133bce3911ce0` | `Kind of Blue (English) 1.1.0.xdelta` | `0f3e3fe03abd53fba7eeb76c43e992eeee807958` |

---

## Known Limitations

- Neither game has been played from start to finish in English yet.
- Not yet tested on real PlayStation 2 hardware (verified in PCSX2).
- **Innocent Black**: the map and notebook screens have not been checked in PCSX2 yet; background TV voiceover in `EVENT_025` is intentionally left unsubtitled (on-screen TV text is translated).
- **Kind of Blue**: mid-game FMVs were checked frame by frame rather than played through in PCSX2; the pawnshop and bonus content have not been checked in-game yet.
- Because the translation is AI-assisted, occasional phrasing quirks or nuance slips may still exist.

See [CHANGELOG.md](CHANGELOG.md) for version history.
