# Round 317 formal integration

[前次の未確定スナップショット](../../data/open316.bin) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/6b04d1ebc1de8ba1f6ce4f0378eefba1c4b312f8/data/round317.bin) ／ [今回の未確定スナップショット](https://github.com/consulojichannel/-jp-houritu/blob/6b04d1ebc1de8ba1f6ce4f0378eefba1c4b312f8/data/open317.bin)

Formal Lean 4.12.0 proof verified (`Round317.lean` SHA-256 `0be24345fec04e5fe4faf8b548e6b4bca8305ea62d0edda4da1e966008907912`, `round317.bin` SHA-256 `2b90570e9429be6b87e3670aa34e6c85f28c1fbb3541c3380341572fd70edf58`, `open317.bin` SHA-256 `932224c5a8da6e41a675a0c3430fbfe36043ce2996691c138f93aa1bcc2e54a4`, `round317heads.bin` SHA-256 `394ce5af4944dd59ac7ec1463e55f3a75145c7e5af71912b97eec813d80414ce`, independent 2-run exit code 0). Parent inputs match R316 published state (`pending316.tsv` `376258b05575094415d9efea5bd00cad2659c216b0fa2a26bd6046c72ad25d4f`, `open316.bin` `c77a1d4a008699ddde3155428daa90d8a023b59f9efe6d74dd8fb6bd13854a26`, `round316.bin` `ad42c66bf1efea5abc55727eb3e078cc1b16c9d40134b33e82d3251bf61eb0ba`). Wave 317 (the opening wave W317 of the third-pass `w317_rewave43_batch_plan.json` series W317..W359 [43 waves, 11,380 citations]; T1_native_pure_high_density, 37 source laws (citations by source kind: 府省令 58, 政令 42, 法律 57) -> 42 destination laws, 67 union pinned current revisions with 12 intersecting; 157 citations, all MainProvision; upstream audits 0915 22, 0950 131, 1135 4; M6-labelled 126) integrates **157** unconditional primary-source confirmed citations (36 same-law `self_prose` + 121 cross-law; reducing remaining unconfirmed to **126,911**, the first time below 127,000) across 37 formal designs (`design2678.md`–`design2714.md`, 0 audit-only designs; 37 adopting source laws -> 42 adopted destination laws): 61 `ch5_ctx_def_abbrev`, 39 `ch6_pinned_official_title_conj`, 36 `self_prose`, 19 `ch2_conj_chain_explicit`, 1 `ch3_same_sent_douhou`, 1 `ch3b_same_sent_pinned_title_douhou_conj`. Strictly held: **0** (none; the prep ledger 157/0 is reproduced exactly by both tracks). Production channels are derived from the primary text; the upstream third-pass labels (`m6a_`/`m6b_` M6 inline-yomikae wrappers, `m3*` self-law modules) map one-to-one to the production role families in both tracks (ch6 39 / ch5 61 / ch2 19 / ch3+ch3b 2 / self_prose 36). Both production tracks now implement, separately, EC#116 (depth-0 attach-chain residual), EC#109/#111+EC#117 (amending / consolidation destination with embedded-citation exemption) and EC#118 (self-law chain head headed by another law, with the self-law other-law token vocabulary extended by `規程`/`基準` at the chain head), all hold-direction only; they fire 0 on W317 and the R317 code reproduces the sealed R316 W316 bundle byte-for-byte (146/69). The Japanese hold-reason map grows to 105 codes (`hold_reason_jp_map_r317.json`, KeyError 0). W317 has no same-title destination (DUP_TITLE_PINS empty; the Option A gate passes synthetic negatives 8/8). `egov_v2/future_wave_preflight.py` registered 14 new revisions (+25 article probes) and extended 44 existing revisions (+118 article probes), bringing total registered revisions from 2,004 to **2,018** while preserving all 54 `S:` probes and the full-coverage guard (38/38 sealed originals and 468/468 SHA256SUMS untouched). Live Wave 317 preflight (`preflight_ready`, 67 edition pins, 67/67 `common_body_projections` covering all 192 W317 articles, 8/8 invalid rejected) passed, and Primary/Independent bundles matched 148/148 files under one-shot `compare_runs.py` (resolution logs byte-identical). S2-enabled `sweep/pages243.py` publishes `hofu-pages` with full incremental tree SHA parity.

## Decisions

- **2678 (`138AC0000000052` 担保付社債信託法 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **2679 (`325AC1000000137` 漁港及び漁場の整備等に関する法律 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **2680 (`325CO0000000277` 船主相互保険組合法施行令 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **2681 (`326AC1000000166` 家畜伝染病予防法 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **2682 (`327AC0000000041` 外務公務員法 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **2683 (`331CO0000000319` 道路整備特別措置法施行令 → 2 dst laws)**: accept **5**; strictly hold **0** (none).
- **2684 (`336AC0000000159` 割賦販売法 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **2685 (`337M50000008020` 地方公務員等共済組合法施行規則 → 1 dst laws)**: accept **9**; strictly hold **0** (none).
- **2686 (`339CO0000000188` 中小企業退職金共済法施行令 → 2 dst laws)**: accept **11**; strictly hold **0** (none).
- **2687 (`349M50002000030` 労働者災害補償保険特別支給金支給規則 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **2688 (`351AC0000000033` 建設労働者の雇用の改善等に関する法律 → 1 dst laws)**: accept **6**; strictly hold **0** (none).
- **2689 (`357CO0000000044` 協同組合による金融事業に関する法律施行令 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **2690 (`361M50000008024` 動力消防ポンプの技術上の規格を定める省令 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **2691 (`363AC0000000040` 港湾労働法 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **2692 (`405CO0000000328` 水産業協同組合法施行令 → 3 dst laws)**: accept **5**; strictly hold **0** (none).
- **2693 (`407AC0000000043` 被災区分所有建物の再建等に関する特別措置法 → 1 dst laws)**: accept **8**; strictly hold **0** (none).
- **2694 (`407AC0000000112` 容器包装に係る分別収集及び再商品化の促進等に関する法律 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **2695 (`409M50000100021` 医薬品の安全性に関する非臨床試験の実施の基準に関する省令 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **2696 (`411CO0000000279` 民間資金等の活用による公共施設等の整備等の促進に関する法律施行令 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **2697 (`412AC0000000125` 一般職の任期付職員の採用及び給与の特例に関する法律 → 1 dst laws)**: accept **8**; strictly hold **0** (none).
- **2698 (`413M60000002004` 沖縄総合事務局組織規則 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **2699 (`414AC0000000052` 農林漁業法人等に対する投資の円滑化に関する特別措置法 → 1 dst laws)**: accept **7**; strictly hold **0** (none).
- **2700 (`414CO0000000019` 地方公共団体の議会の議員及び長の選挙に係る電磁的記録式投票機を用いて行う投票方法等の特例に関する法律施行令 → 3 dst laws)**: accept **7**; strictly hold **0** (none).
- **2701 (`414CO0000000116` 経済連携協定に基づく関税の緊急措置に関する政令 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **2702 (`414M60001400007` 使用済自動車の再資源化等に関する法律施行規則 → 2 dst laws)**: accept **5**; strictly hold **0** (none).
- **2703 (`417M60000040005` 電子情報処理組織を使用して処理する場合における保管金取扱規程等の特例に関する省令 → 2 dst laws)**: accept **3**; strictly hold **0** (none).
- **2704 (`417M60000100037` 医療機器の安全性に関する非臨床試験の実施の基準に関する省令 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **2705 (`420AC0000000056` 保険法 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **2706 (`423M60000080022` プログラムの著作物に係る登録の特例に関する法律施行規則 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **2707 (`424AC0000000083` 株式会社農林漁業成長産業化支援機構法 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **2708 (`424M60000100015` 児童福祉法に基づく指定通所支援の事業等の人員、設備及び運営に関する基準 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **2709 (`425M60000800063` 民間の能力を活用した国管理空港等の運営等に関する法律施行規則 → 2 dst laws)**: accept **4**; strictly hold **0** (none).
- **2710 (`426M60000100088` 再生医療等製品の安全性に関する非臨床試験の実施の基準に関する省令 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **2711 (`427AC0000000042` 水銀による環境の汚染の防止に関する法律 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **2712 (`427M60000080029` 国家戦略特別区域法施行令第三条第三号の文部科学省令で定める基準等を定める省令 → 2 dst laws)**: accept **6**; strictly hold **0** (none).
- **2713 (`502M60001000016` 新型コロナウイルス感染症に対処するための廃棄物の処理及び清掃に関する法律施行規則の特例を定める省令 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **2714 (`503CO0000000137` 過疎地域の持続的発展の支援に関する特別措置法施行令 → 1 dst laws)**: accept **3**; strictly hold **0** (none).

## Counts and ledger integrity

- Accepted difference: **157** unique IDs (`W317-01`: 10, `W317-02`: 12, `W317-03`: 14, `W317-04`: 108, `W317-05`: 6, `W317-06`: 7; roles: `ch2_conj_chain_explicit`: 19, `ch3_same_sent_douhou`: 1, `ch3b_same_sent_pinned_title_douhou_conj`: 1, `ch5_ctx_def_abbrev`: 61, `ch6_pinned_official_title_conj`: 39, `self_prose`: 36; layers: `MainProvision`: 157).
- Audit-only partitions (0 confirmed / all held): **0**; 37 adopting partitions.
- Strictly held in this wave: **0** unique IDs. No guesses, exclusions, or reclassifications.
- `pending317.tsv` / `open317.bin`: **126,911** (`pending316` 127,068 minus 157).
- `round317.bin`: **161,258** rows (`存在` 151,841 + `制定時のみ` 9,416 + `未確定` 1 [`11476`]).

## Editions and verification

All 67 union pinned current editions (37 source + 42 destination laws, 12 intersecting) record API XML SHA-256 and legacy `laws.zip` XML SHA-256 separately (`canonical_xml_equal = true`). Audit-only partitions: 0. The negative mutation audit rejected all 8 synthetic mutations. Lean 4.12.0 (`Lean (version 4.12.0, x86_64-w64-windows-gnu, commit dc2533473114, Release)`) verified `Round317.lean` (`16,642,344` B) twice, independently, with exit code 0 (`Run 1: 3.2004s`, `Run 2: 3.0989s`).
