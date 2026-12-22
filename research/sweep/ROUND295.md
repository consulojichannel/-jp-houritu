# Round 295 formal integration

[前次の未確定スナップショット](../../data/open294.bin) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/2a2466966f20cfa927bc128937be44536fc1866f/data/round295.bin) ／ [今回の未確定スナップショット](https://github.com/consulojichannel/-jp-houritu/blob/2a2466966f20cfa927bc128937be44536fc1866f/data/open295.bin)

Formal Lean 4.12.0 proof verified (`Round295.lean` SHA-256 `f968e77b9f1b20a33098fc11ae635e3814c56d0f61ceefc0d5f543145e15d68b`, `round295.bin` SHA-256 `6cd445e46756dfd0852d405a456154838349d5169af4d7b0c13f6c3ef04de421`, `open295.bin` SHA-256 `2a8ebd416663450c430112eff858fd2ddf174eb68920c91c4c1a3dee7ca01fd0`, `round295heads.bin` SHA-256 `83cc44ca08ee83d0ca8d8120a4c1de87b7d7656403bd7d8c6bdf0ffa1d72c974`, independent 2-run exit code 0). Parent inputs match R294 published state (`pending294.tsv` `5abd498f9d4c29965f09ca9c72f471a573ef0418b27b897265681f345b6c19bf`, `open294.bin` `d07a64aa4d2fccd8ab4f4dbd32bb11a2ed3445c610e51541ac4d86882285214c`, `round294.bin` `4eef6de9f9b38aa2307b456330889ad0d85d21fad6604cd56f3cd482eaf757af`). Wave 295 completes Tier 1 (`w292_batch_plan.json` W295) by integrating **163** unconditional primary-source confirmed citations (all 163 MainProvision prose [66 same-law + 97 cross-law], reducing remaining unconfirmed to **131,523**) across 11 formal designs (`design1301.md`–`design1311.md`, including 1 zero-confirmed audit-only design `design1309.md` [`414M60000012005`, 0/15]; 10 adopting source laws -> 36 adopted destination laws within 43 union pinned current revisions): 66 `self_prose`, 38 `ch6_pinned_official_title_conj`, 30 `ch5_ctx_def_abbrev`, 22 `ch3b_same_sent_pinned_title_douhou`, 3 `ch3b_same_sent_pinned_title_douhou_conj`, 2 `ch4_same_sent_inline_abbrev`, 2 `ch4_same_sent_inline_abbrev_conj`. Strictly held 17 citations (13 `ec23_table_lead_in_paren_excl`, 2 `clause_tail_limiting_paren`, 2 `enclosing_conditional_paren`) remain `未確定` in `pending295.tsv` and `open295.bin` without guessing or exclusion. `egov_v2/future_wave_preflight.py` registered 6 new revisions (+25 article probes, +0 new `S:` probes) and extended 33 existing revisions (+153 article probes), bringing total registered revisions from 1,056 to **1,062** while preserving all 35 prior `S:` probes and full-coverage guard (38/38 sealed originals and 468/468 SHA256SUMS untouched). Live Wave 295 preflight (`preflight_ready`, 43 edition pins, 43/43 `common_body_projections` covering all 207 W295 articles, `fixture-wave295` 8/8 invalid rejected) passed, and Primary/Independent bundles matched 44/44 files under one-shot `compare_runs.py` with full EC#1..EC#57 guards. S2-enabled `sweep/pages243.py` publishes `hofu-pages` with full incremental tree SHA parity.

## Decisions

- **1301 (`307AC0000000020` 手形法 → 1 dst laws)**: accept **15**; strictly hold **0** (none).
- **1302 (`308AC0000000011` 船舶安全法 → 2 dst laws)**: accept **16**; strictly hold **0** (none).
- **1303 (`325AC0000000110` 資産再評価法 → 5 dst laws)**: accept **18**; strictly hold **0** (none).
- **1304 (`329AC0000000165` 自衛隊法 → 6 dst laws)**: accept **18**; strictly hold **0** (none).
- **1305 (`347M50002000044` 労働安全衛生法及びこれに基づく命令に係る登録及び指定に関する省令 → 2 dst laws)**: accept **16**; strictly hold **0** (none).
- **1306 (`414AC0000000014` 沖縄振興特別措置法 → 3 dst laws)**: accept **15**; strictly hold **0** (none).
- **1307 (`414AC0000000153` 電子署名等に係る地方公共団体情報システム機構の認証業務に関する法律 → 2 dst laws)**: accept **17**; strictly hold **0** (none).
- **1308 (`414AC0000000189` 構造改革特別区域法 → 7 dst laws)**: accept **13**; strictly hold **2** (`clause_tail_limiting_paren` 2).
- **1309 (`414M60000012005` 社債、株式等の振替に関する命令 → 3 dst laws) **[audit-only partition: 0 confirmed / all held]****: accept **0**; strictly hold **15** (`ec23_table_lead_in_paren_excl` 13, `enclosing_conditional_paren` 2).
- **1310 (`419AC0000000023` 特別会計に関する法律 → 6 dst laws)**: accept **19**; strictly hold **0** (none).
- **1311 (`423CO0000000112` 東日本大震災の被災者等に係る国税関係法律の臨時特例に関する法律施行令 → 2 dst laws)**: accept **16**; strictly hold **0** (none).

## Counts and ledger integrity

- Accepted difference: **163** unique IDs (`W295-03`: 27, `W295-04`: 62, `W295-05`: 5, `W295-06`: 69; roles: `ch3b_same_sent_pinned_title_douhou`: 22, `ch3b_same_sent_pinned_title_douhou_conj`: 3, `ch4_same_sent_inline_abbrev`: 2, `ch4_same_sent_inline_abbrev_conj`: 2, `ch5_ctx_def_abbrev`: 30, `ch6_pinned_official_title_conj`: 38, `self_prose`: 66; layers: `MainProvision`: 163).
- Audit-only partition (0 confirmed / all held): `1309` (`design1309.md`, `414M60000012005` 社債、株式等の振替に関する命令: 15 strictly held; `map1309.json={}`, `skip1309.json={15:'held'}`, `para1309.json=[{},{}]`, `headers1309.json={}`).
- Strictly held in this wave: **17** unique IDs (`clause_tail_limiting_paren` 2, `ec23_table_lead_in_paren_excl` 13, `enclosing_conditional_paren` 2), still `未確定` in `open295.bin` and `pending295.tsv`. No guesses, exclusions, or reclassifications.
- `pending295.tsv` / `open295.bin`: **131,523** (`pending294` 131,686 minus 163).
- `round295.bin`: **156,646** rows (`存在` 147,229 + `制定時のみ` 9,416 + `未確定` 1 [`11476`]).

## Editions and verification

All 43 union pinned current editions (11 source + 39 destination, 7 intersecting) record API XML SHA-256 and legacy `laws.zip` XML SHA-256 separately (`canonical_xml_equal = true`, `exact_bytes_equal = false` for all). One audit-only partition (`1309`, `414M60000012005`, 0/15 confirmed). The negative mutation audit rejected all 8 synthetic mutations. Lean 4.12.0 (`Lean (version 4.12.0, x86_64-w64-windows-gnu, commit dc2533473114, Release)`) verified `Round295.lean` (`16,293,361` B) twice, independently, with exit code 0 (`Run 1: 4.1113s`, `Run 2: 3.9809s`).
