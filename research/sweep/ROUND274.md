# Round 274 formal integration

[前次の未確定スナップショット](../../data/open273.bin) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/1b29570820ff06280b4abd3f43fd3c31aa5af0ed/data/round274.bin) ／ [今回の未確定スナップショット](https://github.com/consulojichannel/-jp-houritu/blob/1b29570820ff06280b4abd3f43fd3c31aa5af0ed/data/open274.bin)

Formal Lean 4.12.0 proof verified (`Round274.lean` SHA-256 `1a5340a49d4e3f1580d7a0e36146ed4a80f38484160f5a8148bd01cc63f9554c`, `round274.bin` SHA-256 `81e9f32409bec695d3dc7159fa0c8892021b007352983685938be9ac6b25846e`, `open274.bin` SHA-256 `d78c9968df42f165afb40421c485495b5d3784e6520e3dee1484a57a1e00ecb4`, `round274heads.bin` SHA-256 `38602896a3938e0e661dfa30561701a359f4f05917097d1cac5a102a13dca70b`, independent 2-run exit code 0). Parent inputs match R273 published state (`pending273.tsv` `c0b5b86fc98311755f6b236d7225039a8766ea23cbfee04453e1eebd7e69a46b`, `open273.bin` `798712bb5695e388eb24b936017278e4db592dbf20f31891a45c10c676d940d0`, `round273.bin` `272c9c2f6ad1cc309dd2fadc495cf3e6986e3713baf401b5efeec52d09c0d98a`). Upstream Wave 274 formal 4-output bundles, one-shot `compare_runs.py` (`status=equivalent`, 12/12 files identical), and shared binding (`08611fab2436df003cafb7382929bad90d556b00b9a0e9bfce43df784486e025`) were verified prior to integration.

## Decisions

- **C1 薬機則 5 件 (`336M50000100001` / `335AC0000000145`)**: accept **5** unconditional non-table direct references (`273555–273558, 275492`); hold **0**.
- **C2 区画 454 (`427CO0000000043` Art. 14, 19 件)**: accept **14** unconditional references (1 table cell `807278` + 13 non-table direct references) aligned with corrected `design454.md` and `map454`/`skip454`; **strictly hold 5** (`807230–807234`) due to Land Expropriation Act Art. 138(1) proviso items 1–2 non-uniform mutatis mutandis exclusion conditions.
- **C6 Wave 274 区画 458–460 (56 件)**:
  - **458 (`501M60000F00006` Art. 9)**: accept **19** table references (Primary/Independent equivalent).
  - **459 (`501M60001F8A002` Art. 9)**: accept **19** table references (Primary/Independent equivalent).
  - **460 (`324M50004000014` Art. 13-2)**: accept **9** unconditional references (3 table references `66825–66827`, including `66827` inherited `rowspan="2"` Art. 4(1) items 10/12/13 all active, plus 6 non-table direct references `66778, 66786, 66787, 66795, 66796, 66828`, including `66778` corrected Art. 7 Item 1); **strictly hold 9** (`66780, 66788, 66789, 66797, 66798, 66805, 66806, 66809, 66810`) covering range, exception, and conditional scopes (including Art. 4(1)(2) explicitly deleted).

## Counts and ledger integrity

- Accepted difference: **66** unique IDs (`W274-01`: 42, `W274-02`: 3, `W274-03`: 7, `W274-04`: 5, `W274-06`: 9).
- Strictly held (remained `未確定` in `open274.bin` and `pending274.tsv`): **14** unique IDs (C2 conditional proviso 5 + C6 partition 460 range/exception/conditional 9). Zero guesses, zero exclusions/reclassifications.
- `pending274.tsv` / `open274.bin`: **135,045** (`pending273` 135,111 minus 66).
- `round274.bin`: **153,124** rows (`存在` 143,707 + `制定時のみ` 9,416 + `未確定` 1 [`11476`]).
- Web/UI total check: `148,958` (収録版: `148,929` 存在 + 7 削除 + 11 不存在候補 + 8 附則資料不足 + 3 範囲要確認) + `9,416` (制定時のみ) + `135,045` (未確定) = `293,419`.

## Editions and verification

All 14 pinned current editions record API XML SHA-256 and legacy `laws.zip` XML SHA-256 separately (`canonical_xml_equal = true` for all 14). Negative mutation audit rejected all 8 synthetic mutations. Lean 4.12.0 (`Lean (version 4.12.0, x86_64-w64-windows-gnu, commit dc2533473114, Release)`) verified `Round274.lean` (`16,003,330` B) independently twice with exit code 0 (`Run 1: 3.1003s`, `Run 2: 3.0581s`).
