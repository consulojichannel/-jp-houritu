# Round 296 formal integration

[前次の未確定スナップショット](../../data/open295.bin) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/ea0b37a56470a8f136c9718f299029f65df7defd/data/round296.bin) ／ [今回の未確定スナップショット](https://github.com/consulojichannel/-jp-houritu/blob/ea0b37a56470a8f136c9718f299029f65df7defd/data/open296.bin)

Formal Lean 4.12.0 proof verified (`Round296.lean` SHA-256 `85009255fe108b9feb8ea1b5d2d624022601ea483ddcfb7b3876ea7aa23e12f1`, `round296.bin` SHA-256 `4317ff65281937c29d3ebc92644288a6c274cd783c872594e5cd230596a10288`, `open296.bin` SHA-256 `1422d74ab0fc4edea7268a5a1a1ce62829505f5746656263191b41cd8b1a0b15`, `round296heads.bin` SHA-256 `277ab2f62c67d1f70d540cc7a63ebe49e3686fdeb9b17a9f14b848e65758c17b`, independent 2-run exit code 0). Parent inputs match R295 published state (`pending295.tsv` `bd82c5c8f2117ead7471f02b21ac7eab89dfdbe7f3c819920c489923ac002d54`, `open295.bin` `2a8ebd416663450c430112eff858fd2ddf174eb68920c91c4c1a3dee7ca01fd0`, `round295.bin` `6cd445e46756dfd0852d405a456154838349d5169af4d7b0c13f6c3ef04de421`). Wave 296 opens Tier 2 (`w292_batch_plan.json` W296) with a new single-round record of **283** unconditional primary-source confirmed citations (all 283 MainProvision: 272 prose [97 same-law + 175 cross-law] + 11 self-law yomikae table col0, reducing remaining unconfirmed to **131,240**) across 25 formal designs (`design1312.md`–`design1336.md`, 0 audit-only designs; 25 adopting source laws -> 47 adopted destination laws within 57 union pinned current revisions): 97 `self_prose`, 92 `ch6_pinned_official_title_conj`, 59 `ch5_ctx_def_abbrev`, 12 `ch3b_same_sent_pinned_title_douhou`, 11 `table_self_col0`, 10 `ch3b_same_sent_pinned_title_douhou_conj`, 2 `ch2_conj_chain_explicit`. Strictly held 15 citations (5 `trailing_paren_restriction`, 4 `self_table_lead_in_not_yomikae`, 3 `enclosing_conditional_paren`, 1 `clause_tail_exclusion_paren`, 1 `ec32_chain_final_nokitei_paren_cond_or_excl`, 1 `ec32_nokitei_paren_cond_or_excl`) remain `未確定` in `pending296.tsv` and `open296.bin` without guessing or exclusion. `egov_v2/future_wave_preflight.py` registered 9 new revisions (+45 article probes, +0 new `S:` probes) and extended 40 existing revisions (+236 article probes), bringing total registered revisions from 1,062 to **1,071** while preserving all 35 prior `S:` probes and full-coverage guard (38/38 sealed originals and 468/468 SHA256SUMS untouched). Live Wave 296 preflight (`preflight_ready`, 57 edition pins, 57/57 `common_body_projections` covering all 330 W296 articles, `fixture-wave296` 8/8 invalid rejected) passed, and Primary/Independent bundles matched 100/100 files under one-shot `compare_runs.py` with full EC#1..EC#59 guards. S2-enabled `sweep/pages243.py` publishes `hofu-pages` with full incremental tree SHA parity.

## Decisions

- **1312 (`314AC0000000073` 船員保険法 → 3 dst laws)**: accept **10**; strictly hold **1** (`trailing_paren_restriction` 1).
- **1313 (`321AC0000000040` 企業再建整備法 → 1 dst laws)**: accept **11**; strictly hold **0** (none).
- **1314 (`322AC0000000050` 労働者災害補償保険法 → 2 dst laws)**: accept **10**; strictly hold **0** (none).
- **1315 (`324AC0000000270` 私立学校法 → 2 dst laws)**: accept **9**; strictly hold **2** (`ec32_chain_final_nokitei_paren_cond_or_excl` 1, `ec32_nokitei_paren_cond_or_excl` 1).
- **1316 (`325AC0000000218` 港湾法 → 4 dst laws)**: accept **12**; strictly hold **0** (none).
- **1317 (`326AC0000000185` 道路運送車両法 → 2 dst laws)**: accept **13**; strictly hold **0** (none).
- **1318 (`328AC0000000014` 麻薬及び向精神薬取締法 → 2 dst laws)**: accept **11**; strictly hold **0** (none).
- **1319 (`331AC0000000007` 道路整備特別措置法 → 2 dst laws)**: accept **13**; strictly hold **0** (none).
- **1320 (`332AC0000000161` 自然公園法 → 1 dst laws)**: accept **14**; strictly hold **0** (none).
- **1321 (`337M50000008020` 地方公務員等共済組合法施行規則 → 2 dst laws)**: accept **14**; strictly hold **0** (none).
- **1322 (`342AC0000000081` 住民基本台帳法 → 2 dst laws)**: accept **9**; strictly hold **2** (`trailing_paren_restriction` 2).
- **1323 (`345CO0000000335` 著作権法施行令 → 1 dst laws)**: accept **13**; strictly hold **1** (`enclosing_conditional_paren` 1).
- **1324 (`351AC0000000088` 揮発油等の品質の確保等に関する法律 → 1 dst laws)**: accept **10**; strictly hold **0** (none).
- **1325 (`359AC0000000086` 電気通信事業法 → 1 dst laws)**: accept **12**; strictly hold **1** (`clause_tail_exclusion_paren` 1).
- **1326 (`361AC0000000066` 外国弁護士による法律事務の取扱い等に関する法律 → 2 dst laws)**: accept **14**; strictly hold **0** (none).
- **1327 (`401AC0000000091` 民事保全法 → 1 dst laws)**: accept **12**; strictly hold **0** (none).
- **1328 (`410CO0000000412` 介護保険法施行令 → 3 dst laws)**: accept **7**; strictly hold **3** (`enclosing_conditional_paren` 2, `trailing_paren_restriction` 1).
- **1329 (`411AC0000000225` 民事再生法 → 4 dst laws)**: accept **12**; strictly hold **0** (none).
- **1330 (`413M60000100001` 厚生労働省組織規則 → 1 dst laws)**: accept **10**; strictly hold **0** (none).
- **1331 (`418AC0000000108` 信託法 → 2 dst laws)**: accept **7**; strictly hold **4** (`self_table_lead_in_not_yomikae` 4).
- **1332 (`418M60000100171` 障害者の日常生活及び社会生活を総合的に支援するための法律に基づく指定障害福祉サービスの事業等の人員、設備及び運営に関する基準 → 2 dst laws)**: accept **12**; strictly hold **0** (none).
- **1333 (`423AC0000000052` 家事事件手続法 → 2 dst laws)**: accept **14**; strictly hold **0** (none).
- **1334 (`429M60000200063` 農業保険法施行規則 → 2 dst laws)**: accept **10**; strictly hold **1** (`trailing_paren_restriction` 1).
- **1335 (`430AC0000000080` 特定複合観光施設区域整備法 → 2 dst laws)**: accept **12**; strictly hold **0** (none).
- **1336 (`506AC0000000018` 地域における生物の多様性の増進のための活動の促進等に関する法律 → 5 dst laws)**: accept **12**; strictly hold **0** (none).

## Counts and ledger integrity

- Accepted difference: **283** unique IDs (`W296-01`: 11, `W296-02`: 2, `W296-03`: 42, `W296-04`: 160, `W296-05`: 4, `W296-06`: 64; roles: `ch2_conj_chain_explicit`: 2, `ch3b_same_sent_pinned_title_douhou`: 12, `ch3b_same_sent_pinned_title_douhou_conj`: 10, `ch5_ctx_def_abbrev`: 59, `ch6_pinned_official_title_conj`: 92, `self_prose`: 97, `table_self_col0`: 11; layers: `MainProvision`: 283).
- Audit-only partitions: **0** (all 25 designs adopt 7–14 unconditional citations).
- Strictly held in this wave: **15** unique IDs (`clause_tail_exclusion_paren` 1, `ec32_chain_final_nokitei_paren_cond_or_excl` 1, `ec32_nokitei_paren_cond_or_excl` 1, `enclosing_conditional_paren` 3, `self_table_lead_in_not_yomikae` 4, `trailing_paren_restriction` 5), still `未確定` in `open296.bin` and `pending296.tsv`. No guesses, exclusions, or reclassifications.
- `pending296.tsv` / `open296.bin`: **131,240** (`pending295` 131,523 minus 283).
- `round296.bin`: **156,929** rows (`存在` 147,512 + `制定時のみ` 9,416 + `未確定` 1 [`11476`]).

## Editions and verification

All 57 union pinned current editions (25 source + 49 destination, 17 intersecting) record API XML SHA-256 and legacy `laws.zip` XML SHA-256 separately (`canonical_xml_equal = true`, `exact_bytes_equal = false` for all). Zero audit-only partitions. The negative mutation audit rejected all 8 synthetic mutations. Lean 4.12.0 (`Lean (version 4.12.0, x86_64-w64-windows-gnu, commit dc2533473114, Release)`) verified `Round296.lean` (`16,309,580` B) twice, independently, with exit code 0 (`Run 1: 3.8591s`, `Run 2: 4.0965s`).
