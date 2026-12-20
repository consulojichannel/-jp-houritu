# 法譜　第201次の再検査

[第200次](ROUND200.md) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/e17f83acbc8d8c60ef43cfdb2e17745a5a874f73/data/round201.bin) ／ [未確定](https://github.com/consulojichannel/-jp-houritu/blob/e17f83acbc8d8c60ef43cfdb2e17745a5a874f73/data/open201.bin) ／ [反例検査](audit201.py)

元260,046件のうち収録版114,934件、制定時限定4,997件、未確定140,115件（別管理373件を含む）。前回の全147,970行を維持し、収録版の参照先84件を追加した。個別適用は未判定。

[出典 e-Gov 法令API v2](https://laws.e-gov.go.jp/api/2/swagger-ui/)（PDL1.0）を加工。

- [第48条の表](https://laws.e-gov.go.jp/api/2/law_data/426M60000008085_20261015_508M60004008021?response_format=json&law_full_text_format=xml)の20行で読替前の22箇所を照合。置換部分の直前に残る「法」「令」を区別し、本命令7件、法律24件、政令17件を確認。799035は令第31条、799036は令第27条第3項。
- [租税条約関係の施行令第2条の4](https://laws.e-gov.go.jp/api/2/law_data/362CO0000000335_20260521_506CO0000000150?response_format=json&law_full_text_format=xml)の6表で上欄20件、下欄16件を確認。456773と456795は下欄の明示に従い、特例法第3条の2第16項と第20項に分けた。
- 地方税法施行令の当初附則16件は[2017年版](https://laws.e-gov.go.jp/api/2/law_data/325CO0000000245_20170401_429CO0000000118?response_format=json&law_full_text_format=xml)で全件原語一致。[引用元と同日版](https://laws.e-gov.go.jp/api/2/law_data/325CO0000000245_20260521_508CO0000000038?response_format=json&law_full_text_format=xml)と[収録版](https://laws.e-gov.go.jp/api/2/law_data/325CO0000000245_20261211_508CO0000000083?response_format=json&law_full_text_format=xml)で指定号がない8件と指定号に原語がない4件は未確定に残し、第18条の7の2の4件だけを採用。

改変840件を拒否。LRU上限24MiB。統合21.1529秒、5ヒット11ミス。模擬変更6件再計算・78件再利用で全件と一致。

未確定一覧 SHA256 `c3aea76eba23c849a6171a1940757f72852e8993779f5c393d145e58d20d106f`
