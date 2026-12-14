# 法譜の画面と動き

参照元から先へ関係を追えること、読みたい箇所を動かさないことを優先した。指定された公開リポジトリを用途で比較した。以下の実装やアセットを転載・導入していない。

- [Affect UI](https://github.com/flohoeller/affectui) のように、処理と根拠を段階で見せる考え方を参考にした。回答後に根拠と履歴を展開する。
- [Motion](https://github.com/motiondivision/motion)、[Anime.js](https://github.com/juliangarnier/anime)、[Shifty](https://github.com/jeremyckahn/shifty)、[TweenJS](https://github.com/CreateJS/TweenJS) の補間と切替を比較し、ペイン切替を160ms、根拠表示を230〜260msのCSSで行う。画面遷移はアニメーション完了を待たない。
- [Manim](https://github.com/ManimCommunity/manim)、[Motion Canvas](https://github.com/motion-canvas/motion-canvas) の説明図を参考に、選択点から参照線を350ms、年表の線を450msで展開する。
- [Konva](https://github.com/konvajs/konva)、[Two.js](https://github.com/jonobr1/two.js)、[LUME](https://github.com/lume/lume) の対話型描画を比較。ノートはフォーカス可能なSVG、表紙はThree.jsの三次元座標とSVGの組合せにした。表紙には初版の民法施行法から民法への51行を使用。大点は法令、そこからの線は条の所属、法令間の線は参照、橙色は番号不一致候補。位置は表示上の配置で法的距離ではない。
- [Remotion Skills](https://github.com/remotion-dev/skills)、[Lottie Web](https://github.com/airbnb/lottie-web)、[gifenc](https://github.com/mattdesl/gifenc) は動画や事前制作素材の配布が主な候補。本文を操作中にも読めるよう、今回は動画の自動再生や画像フレームの配布を避けた。

表紙の回転は画面外・非表示タブで停止、モバイルではフレーム頻度を下げた。動きの軽減設定では初期停止し、手動で再生できる。WebGL不要。Three.jsの取得に失敗しても組込み座標計算で表示する。本文は図の外に配置した。
