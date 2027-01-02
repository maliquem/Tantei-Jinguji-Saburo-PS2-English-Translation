# Changelog

## Version 1.1.0 (2027-01-02)

### Both Games — Full Editorial Revision & Texture Cleanup
- Completed 100% of recurring character `VoiceProfile`s in both game Bibles, followed by a full 4-phase editorial pass (Phase 0 diagnostics, Phase 1 comedy/drama/voice polish with locked IDs, Phase 2 term/tag/menu/VWF syntactic reflow, and Phase 3 parallel Map + blinded 3A/3B A/B judging adopting only strict monotonic wins).

### Innocent Black (*SLPM-65173*) — Version 1.1.0
- **Editorial & dialogue**: 100 Phase 1 comedy/pun/drama/voice fixes (`1,748` IDs locked), eliminated all `AI_SLOP` (`9 -> 0`) and `WOODEN` (`1 -> 0`) flags, reduced `CRUTCH_REPETITION` (`142 -> 104`), fixed `S21_006_0215` (*Miyoshi*) and `新宿南口` (*Shinjuku's South Exit* across 14 blocks), adopted **102 strict monotonic A/B wins** across 71 blocks, and tightened 5 `STMV` subtitle cues (`<= 21.0 CPS`). **5,792** changed lines vs v1.0.0.
- **Menus & textures**: fixed `S13_014` (`Mob`) so **all 662 multi-column menus have 0 overflows**; cleaned the 5 rounded pill verb buttons in `exe/SLPM_651_d5850.png` (exact per-row fill, zero glyph ghosts).
- **Verified**: `teste_reescreve.py black` 868/868 OK; round-trip `.xdelta` reconstruction matches ISO SHA-1 `324253147e1e47b4394926bd96cc40c0fdaaf352` byte-for-byte (`9ff3f5caaac305e5813ce6fb78b2e50cdd32200c`).

### Kind of Blue (*SLPM-65576*) — Version 1.1.0
- **Editorial & dialogue**: 669 Phase 1 comedy/pun/voice edits (`3,473` IDs locked; `S33_033–041` puzzles preserved byte-identically), fixed `源田 -> Nishiwaki`, unified Togashi's unit (`Special Affairs Unit 1`) and `Pegasus` plurals, fixed malformed tag `S34_000_0092`, reduced `voice_similarity_alerts` (`122 -> 8`) and `CRUTCH_REPETITION` (`296 -> 252`), and adopted **81 strict monotonic A/B wins**. **22,933** changed lines vs v1.0.0.
- **Menus & textures**: shortened overflowing `op 54` menu labels (**0 gameplay overflows** across 998 multi-column menus); redrawn `"Examination"` button (`SPR_S35_000_28380.png`) with zero letter overlap.
- **Verified**: `teste_reescreve.py blue` 1,190/1,190 OK; all 27 FMVs re-verified (`0.00–0.08 s` max delay); round-trip `.xdelta` reconstruction matches ISO SHA-1 `d7255ecd549f993c73fcf836d13133bce3911ce0` byte-for-byte (`0f3e3fe03abd53fba7eeb76c43e992eeee807958`).

---

## Version 1.0.0 (2026-12-31)

### Innocent Black (*SLPM-65173*) — Version 1.0.0
- **Native subtitles for all 24 audio-only spoken tracks (`STMV/*.STM`)**: added timed English subtitles (248 lines across 13 script blocks) rendered directly in the native PS2 dialogue box for every previously unsubtitled audio-only recording in the game:
  - **Cassette tapes (`S14_007`, Tapes 1–3)**: `41.STM`–`44.STM` aligned with the game's translated second-listen transcripts, preserving mystery-fairness speaker reveals.
  - **Wiretap recordings (`S22_172`, 3rd–5th Floor bugs)**: `35.STM`–`40.STM`.
  - **Voiced story scenes & flashbacks**: `32.STM`–`34.STM`, `46.STM`–`51.STM`, `54.STM`–`56.STM` (including Ninomiya & Hazuki's flashback argument in `S02_010`, Touko's farewell in `S11_042`, Aizawa/Enami crime-scene clips, and Li's scenes; pure-SFX tracks `45`, `52`, `53` remain unsubtitled).
  - **Unlockable bonus audio dramas**: `57.STM` (*"Elevator"*, `S29_032`) and `58.STM` (*"Excellent Diet Belt"*, `S29_033`), with full button-skip support and automatic dialogue-box close during silence/outro.
- **Engine enhancement (`SLPM_651.73`)**: lightweight, idempotent MIPS32/R5900 patch (repurposing unused `op 0x92` with 356/560 bytes) providing instant crisp-white subtitle rendering immune to Config Text Speed, automatic line clearing/box closing without button prompts, and PS2 frame-accurate drift compensation (≤ `0.083s` across all 24 tracks).
- **Verified**: in-place `.DAT` patching keeps exact ISO size (`3,902,478,336` bytes), round-trip `.xdelta` reconstruction matches ISO SHA-1 `8e091ffe4160190451a02eea003b6c7bb04d6aa4` byte-for-byte, and live PCSX2 testing verified crisp white rendering, clean transitions, and clean boot/New Game.

### Kind of Blue (*SLPM-65576*) — Version 1.0.0
- **Promoted to v1.0.0** after completing the full audio audit across all `STM/`, `STM2/30..39.STM`, and all 96 streams in `STM2/VOICE.DAT` — confirmed zero unsubtitled spoken cassette tapes exist (Eddie's tape `34.STM` is wordless vocal jazz scat; Toba's answering-machine messages `36`–`38.STM` already have native timed subtitles translated to English).
- **Complete translation verified**: all 1,188 active script scenes (209,399 lines), 582 redrawn textures, and 27 translated FMVs present and verified (ISO SHA-1 `3ab828cc26f84459398813e509322ef71574a48f`, patch SHA-1 `2607a51ef770990bca1ef48dfa67b5cda8950eb3`).

---

## Innocent Black v0.3.2 / Kind of Blue v0.2 (2026-12-29)

### Innocent Black (*SLPM-65173*) — Version 0.3.2
- **Full script & FMV audit**: verified all 866 active script scenes (70,425 lines) and audited all 443 movies (full Whisper `large-v3` speech scan + targeted manual audio checks). No untranslated scenes or spoken FMVs remain.
- **FMV subtitle fixes & timing** (re-encoded 4 FMVs with the same **Noto Sans** 24 px font):
  - `EVENT_015`: refined line `#09` wording.
  - `EVENT_021`: fixed line `#01` (`"You bastard…"`), standardized `"Pops!"` → `"Boss!"` (`#03`, `#10`, `#14`, `#30`), and fixed subtitle overlaps between `#33`–`#35`.
  - `EVENT_025`: fixed line `#05`, restored missing `"turn right"` in line `#27`, and normalized `"HK6"` → `"HK-6"` (`#28`, `#29`).
  - `EVENT_026`: corrected opening line `#00` (`"He's the one who… Touko…"`) and standardized `"Doctor"` → `"Boss"` (`#04`, `#09`, `#12`).
- **Timing guard**: clamped generated subtitle end times to prevent overlap into subsequent cues (`0` overlaps across all 347 lines).
- **Verified**: round-trip `.xdelta` reconstruction matches ISO SHA-1 `4ec5022be2b014da83f280d7aeeb14ff57a4f9b2`; 11/11 extracted frames passed visual inspection.

### Kind of Blue (*SLPM-65576*) — Version 0.2
- **No changes** (remains at version **0.2**, ISO SHA-1 `3ab828cc26f84459398813e509322ef71574a48f`).
- **Verified**: all 1,188 active script scenes (209,399 lines) and all 27 translated FMVs are present in the patch. Remaining 18 movies contain only logos, instrumental music, ambient sound, or English-sung/English-card audio.

---

## Version 0.3.1 (2026-12-28)

### Innocent Black (*SLPM-65173*)
- Fixed choice menu options that overflowed the text box (shortened labels).
- Added English subtitles to all 26 spoken FMV movies.

---

## Version 0.3 (2026-12-27)

### Innocent Black (*SLPM-65173*)
- Fixed the title screen where `"Detective Adventure Game"` was clipped (`SCR_S30_000_29000`).

---

## Version 0.2

### Both games
- Added English FMV subtitles for *Kind of Blue* spoken movies, plus translated logos, fiction notices, series title cards, TV captions, and credits in both games.

---

## Version 0.1 (2026-12-18)
- Initial English release for both PlayStation 2 games (dialogue, menus, profiles, notebook, maps, signs, save screens, and redrawn in-game textures).
