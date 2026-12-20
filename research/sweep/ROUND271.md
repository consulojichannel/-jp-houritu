# 法譜　第271次（固定入力・未公開）

[第270次](ROUND270.md) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/2252e815089bdbd60a5409f06e358ad2170a5f2c/data/round271.bin) ／ [未確定スナップショット](https://github.com/consulojichannel/-jp-houritu/blob/2252e815089bdbd60a5409f06e358ad2170a5f2c/data/open271.bin)

## ID保全

元260,046 IDの内訳を収録版119,826、制定時限定4,997、第271次で参照先確認57、未確定135,166とした。合計は260,046。57件の内訳は表内54、表外本文参照3。表外3件は全文位置と原XMLの版・SHAを確認し、表列に算入していない。個別適用は未判定。

第270次の `pending270.tsv` SHA-256 は `155063dddc2a43c13ac0cc7db27c8d4327c93d321bf8fce006199f3ad15eb457`。固定 `pending271.tsv` SHA-256 は `2ff54e0729b9fe5c8e26efbb30a0dd95e0226afa826ca7f5dc13026348c88e32`。固定 `open271.bin` SHA-256 は `afc73b97aea68a35b8ea6c2fccc31da724bd9834cccab0d100246602642f7bcc`。

## 検査・根拠

既存 `audit270.py` は135,223未確定、58移動、8負例拒否を通過。parts269/270、evidence270、delta270、attack270ledger、preview270の記録は [ローカル台帳](../../../egov_v2/local_ledger271/REPORT.md) とマニフェストに保存した。design449〜451の表内54件と表外3件はローカル台帳・[表外位置記録](../../../egov_v2/local_ledger271/outside_check271.md) に位置・参照先・版SHAと限界を記載。

第271次の分割Lean証明は別担当で通過済み。参照先Lean証明は2条の根拠補完を担当者が継続中で、標準 `Round271.lean` と `round271.bin` は専任の隔離証明担当へ委任した。この統合担当はそれらを生成していない。分割証明と参照先証明は別成果として扱う。

## 次次の作業

452〜454の独立設計を基に生成・比較を行った結果は第272次記録に保存した。452のみ統合採用し、453・454の38 IDはpendingに保持した。454は設計と生成結果の不一致を理由に再生成せず、独立原因分析に委ねた。
