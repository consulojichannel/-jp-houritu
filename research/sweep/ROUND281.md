# Round 281 formal integration

[前次の未確定スナップショット](../../data/open280.bin) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/a3a4eeaa754591b91da1b4213f71442f917c8ae4/data/round281.bin) ／ [今回の未確定スナップショット](https://github.com/consulojichannel/-jp-houritu/blob/a3a4eeaa754591b91da1b4213f71442f917c8ae4/data/open281.bin)

Formal Lean 4.12.0 proof verified (`Round281.lean` SHA-256 `b3e571a29efdd9e2a4a089e09b410ee5551bc3203f7f7aa0a526127891c21277`, `round281.bin` SHA-256 `8bc0c8a5c336a58aa98d57cba6c37908b58f7cf1efffe9d77f3cc20963a0fbeb`, `open281.bin` SHA-256 `49187bcee5c5f07fdc42319e620a2ce845c8a70df735b07643e65f7deebfe672`, `round281heads.bin` SHA-256 `7dcf09d5cc12265b0d72aed9eeec40d6b3f9d25145f8467f0b3e628b71bf8e2e`, independent 2-run exit code 0). Parent inputs match R280 published state (`pending280.tsv` `4ca0f99b5a5bfe2456dcfc219dc1687338de291301efd1677447baf558577e03`, `open280.bin` `a8bbfc9b1afb709161912ef27a93756fd1c870f7217a8e596093177d13a38377`, `round280.bin` `ed57a6e2077b65c49f854733d9c527c4543472d511b44698dac3fcafc9bc5ed6`). Wave 281 integrates 122 unconditional primary-source confirmed citations across 12 current pinned laws (`design543.md`–`design554.md`): 11 isolated Act prose self-law citations (`2045_syntax`), 20 Kaigo Hokenho P4 reading-replacement table `col0` citations (direct P4 self-law subject verified with 0/40 cross-law negative control), and 91 `col1`/`col2` table citations (governing lead-in self-law, host `col0` single structural unit, >=3-char verbatim `col1` host match, clean host/`H_sub` context, target unit existence). Strictly held 12 citations (11 short <3-char `col1` conservative holds + 1 `complex_col0_cell` `JP261214-331213`) remain `未確定` in `pending281.tsv` and `open281.bin` without guessing or exclusion. Three missing Wave 281 revision probes were added to `egov_v2/future_wave_preflight.py` (full-coverage guard preserved; 38/38 sealed originals and 468/468 SHA256SUMS untouched). Live Wave 281 preflight (`preflight_ready`, 12 edition pins, 12/12 `common_body_projections`, `fixture-wave281` 8/8 invalid rejected) passed, and Primary/Independent bundles matched 48/48 files under one-shot `compare_runs.py`. GitHub Pages long-term S2 capacity reduction (retiring 362 main-archived legacy packs + rewriting 158 legacy MD links to `main` blob URLs) is deployed with `sweep/pages243.py`.

## Decisions

- **543 (`322AC0000000054` 昭和二十二年法律第五十四号（私的独占の禁止及び公正取引の確保に関する法律）)**: accept **21**; strictly hold **0** (none).
- **544 (`323AC0000000025` 金融商品取引法)**: accept **4**; strictly hold **0** (none).
- **545 (`325AC1000000100` 公職選挙法)**: accept **1**; strictly hold **0** (none).
- **546 (`342AC0000000081` 住民基本台帳法)**: accept **3**; strictly hold **3** (`col1_short_lt3` 2, `complex_col0_cell` 1).
- **547 (`359AC0000000086` 電気通信事業法)**: accept **11**; strictly hold **4** (`col1_short_lt3` 4).
- **548 (`401AC0000000083` 貨物自動車運送事業法)**: accept **2**; strictly hold **0** (none).
- **549 (`407M50000100033` 原子爆弾被爆者に対する援護に関する法律施行規則)**: accept **12**; strictly hold **5** (`col1_short_lt3` 5).
- **550 (`407M50000200040` 動物用医療機器及び動物用体外診断用医薬品の製造管理及び品質管理に関する省令)**: accept **2**; strictly hold **0** (none).
- **551 (`409AC0000000123` 介護保険法)**: accept **54**; strictly hold **0** (none).
- **552 (`411AC0000000081` 住宅の品質確保の促進等に関する法律)**: accept **6**; strictly hold **0** (none).
- **553 (`419AC1000000051` 日本国憲法の改正手続に関する法律)**: accept **3**; strictly hold **0** (none).
- **554 (`426AC0000000068` 行政不服審査法)**: accept **3**; strictly hold **0** (none).

## Counts and ledger integrity

- Accepted difference: **122** unique IDs (`W281-01`: 111, `W281-04`: 10, `W281-05`: 1; roles: `col0`: 20, `col1`: 41, `col2`: 50, `prose`: 11).
- Strictly held in this wave: **12** unique IDs (`col1_short_lt3` 11, `complex_col0_cell` 1), still `未確定` in `open281.bin` and `pending281.tsv`. No guesses, exclusions, or reclassifications.
- `pending281.tsv` / `open281.bin`: **134,462** (`pending280` 134,584 minus 122).
- `round281.bin`: **153,707** rows (`存在` 144,290 + `制定時のみ` 9,416 + `未確定` 1 [`11476`]).

## Editions and verification

All 12 pinned current editions record API XML SHA-256 and legacy `laws.zip` XML SHA-256 separately (`canonical_xml_equal = true`, `exact_bytes_equal = false` for all). The negative mutation audit rejected all 8 synthetic mutations. Lean 4.12.0 (`Lean (version 4.12.0, x86_64-w64-windows-gnu, commit dc2533473114, Release)`) verified `Round281.lean` (`16,039,523` B) twice, independently, with exit code 0 (`Run 1: 3.1502s`, `Run 2: 2.8994s`).
