# Changelog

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
