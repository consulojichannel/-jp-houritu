# Round 285 formal integration

[前次の未確定スナップショット](../../data/open284.bin) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/748d8d79f3fcf59de9761633f7b0e250cf34b0f0/data/round285.bin) ／ [今回の未確定スナップショット](https://github.com/consulojichannel/-jp-houritu/blob/748d8d79f3fcf59de9761633f7b0e250cf34b0f0/data/open285.bin)

Formal Lean 4.12.0 proof verified (`Round285.lean` SHA-256 `220dca48e1afa86204b83df42e20e26029aa45976ad2fa4fa4f23ebd02029a49`, `round285.bin` SHA-256 `3e681e79f97c465293ea7b24156772d6c9352402b8e17c4a4a3dc0883490d1f0`, `open285.bin` SHA-256 `1ecaf68359d23819b51b630d683054a9bcedb9be86b358d412346cd5f6850034`, `round285heads.bin` SHA-256 `d6fef41be9aa1cd288cb71c29981469ec2c275de175da1e4f43d8b1cb39d5152`, independent 2-run exit code 0). Parent inputs match R284 published state (`pending284.tsv` `bd4a3b5b0603a0e2492b38ff8d782ccba9d1f251f5a96a74f03d541a3c9eae89`, `open284.bin` `bd5ebf640c455a14e3e50e88bab9784ad9c30c6842652280e3c348be3eab3233`, `round284.bin` `cbc0a58b72d649032af7e0cb31a71e3e9fcffe3128b943a4389305942366e13b`). Wave 285 integrates 142 unconditional primary-source confirmed cross-law citations across 14 formal designs (`design671.md`–`design684.md`, 0 audit-only designs; 14 source laws -> 73 adopted destination laws within 93 union pinned current revisions; MainProvision 141 + original SupplProvision 1 `JP261214-617872` [`414M60000008013:1` -> `414AC0000000162:S:8`, `orig=1, amend=0`]): 138 explicit-LawNum conjunctive-chain cross-law citations (`ch2_conj_chain_explicit`), 3 same-sentence `同法`/`同令` cross-law citations (`ch3_same_sent_douhou`), and 1 same-sentence `同法` conjunctive-chain cross-law citation (`ch3_same_sent_douhou_conj`). Strictly held 9 citations (4 `enclosing_conditional_paren`, 3 `trailing_paren_restriction` incl. original SupplProvision `JP261214-619086`, 1 `clause_tail_exclusion_paren` `JP261214-863473`, 1 `clause_tail_limiting_paren` `JP261214-800368`) remain `未確定` in `pending285.tsv` and `open285.bin` without guessing or exclusion. Eighty-eight newly required Wave 285 revision probes (incl. 2 `S:<art>` original-`SupplProvision` probes: `410AC0000000091:S:5`, `414AC0000000162:S:8`) and 5 extended existing revision probes were registered in `egov_v2/future_wave_preflight.py` (total 236 revisions, 10 `S:` probes; full-coverage guard preserved; 38/38 sealed originals and 468/468 SHA256SUMS untouched). Live Wave 285 preflight (`preflight_ready`, 93 edition pins, 93/93 `common_body_projections` incl. 2/2 `S:` original SupplProvision, `fixture-wave285` 8/8 invalid rejected) passed, and Primary/Independent bundles matched 56/56 files under one-shot `compare_runs.py`. S2-enabled `sweep/pages243.py` publishes `hofu-pages` with full incremental tree SHA parity.

## Decisions

- **671 (`339CO0000000383` 宅地建物取引業法施行令 → 11 dst laws)**: accept **11**; strictly hold **1** (`enclosing_conditional_paren` 1).
- **672 (`406CO0000000265` 行政手続法施行令 → 3 dst laws)**: accept **7**; strictly hold **0** (none).
- **673 (`406CO0000000413` 不動産特定共同事業法施行令 → 10 dst laws)**: accept **12**; strictly hold **1** (`enclosing_conditional_paren` 1).
- **674 (`406M50000100063` 中国残留邦人等の円滑な帰国の促進並びに永住帰国した中国残留邦人等及び特定配偶者の自立の支援に関する法律施行規則 → 4 dst laws)**: accept **7**; strictly hold **3** (`enclosing_conditional_paren` 1, `trailing_paren_restriction` 2).
- **675 (`414M60000008013` 住民基本台帳法別表第一から別表第六までの総務省令で定める事務を定める省令 → 14 dst laws) [SupplProvision]**: accept **16**; strictly hold **1** (`trailing_paren_restriction` 1).
- **676 (`414M60000800066` 都市再生特別措置法施行規則 → 1 dst laws)**: accept **7**; strictly hold **0** (none).
- **677 (`415M60000080057` 国立大学法人法施行規則 → 5 dst laws)**: accept **5**; strictly hold **0** (none).
- **678 (`416CO0000000168` 特定都市河川浸水被害対策法施行令 → 5 dst laws)**: accept **9**; strictly hold **0** (none).
- **679 (`416CO0000000275` 武力攻撃事態等における国民の保護のための措置に関する法律施行令 → 7 dst laws)**: accept **15**; strictly hold **0** (none).
- **680 (`416CO0000000398` 景観法施行令 → 7 dst laws)**: accept **9**; strictly hold **0** (none).
- **681 (`416M60000400074` 独立行政法人中小企業基盤整備機構の産業基盤整備業務を除く業務に係る業務運営、財務及び会計並びに人事管理に関する省令 → 3 dst laws)**: accept **5**; strictly hold **0** (none).
- **682 (`421M60000002048` 消費者安全法施行規則 → 7 dst laws)**: accept **18**; strictly hold **0** (none).
- **683 (`426M6000000A005` 行政手続における特定の個人を識別するための番号の利用等に関する法律別表の主務省令で定める事務を定める命令 → 12 dst laws)**: accept **12**; strictly hold **2** (`clause_tail_limiting_paren` 1, `enclosing_conditional_paren` 1).
- **684 (`504M60004008001` 地方公共団体情報システムの標準化に関する法律第二条第一項に規定する標準化対象事務を定める政令に規定するデジタル庁令・総務省令で定める事務を定める命令 → 8 dst laws)**: accept **9**; strictly hold **1** (`clause_tail_exclusion_paren` 1).

## Counts and ledger integrity

- Accepted difference: **142** unique cross-law IDs (`W285-03`: 8, `W285-04`: 129, `W285-06`: 5; roles: `ch2_conj_chain_explicit`: 137, `ch3_same_sent_douhou`: 3, `ch3_same_sent_douhou_conj`: 1, `cross_suppl`: 1; layers: `MainProvision`: 141, `SupplProvision`: 1).
- Strictly held in this wave: **9** unique IDs (`clause_tail_exclusion_paren` 1, `clause_tail_limiting_paren` 1, `enclosing_conditional_paren` 4, `trailing_paren_restriction` 3), still `未確定` in `open285.bin` and `pending285.tsv`. No guesses, exclusions, or reclassifications.
- `pending285.tsv` / `open285.bin`: **133,894** (`pending284` 134,036 minus 142).
- `round285.bin`: **154,275** rows (`存在` 144,858 + `制定時のみ` 9,416 + `未確定` 1 [`11476`]).

## Editions and verification

All 93 union pinned current editions (14 source + 79 destination) record API XML SHA-256 and legacy `laws.zip` XML SHA-256 separately (`canonical_xml_equal = true`, `exact_bytes_equal = false` for all). All 14 partitions (`design671.md`–`design684.md`) contain 5–18 unconditional confirmed citations (0 audit-only partitions). The negative mutation audit rejected all 8 synthetic mutations. Lean 4.12.0 (`Lean (version 4.12.0, x86_64-w64-windows-gnu, commit dc2533473114, Release)`) verified `Round285.lean` (`16,099,523` B) twice, independently, with exit code 0 (`Run 1: 2.8989s`, `Run 2: 2.8544s`).
