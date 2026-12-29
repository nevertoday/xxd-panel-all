<div align="center">

# XXD Panel All｜スタイル総合カタログ

**514 種類の写真スタイルの総合入口。写真と用途を伝えれば、スタイル選び、比較、一括生成を手伝います。**

<a href="README.md">简体中文</a> · <a href="README.en.md">English</a> · <strong>日本語</strong> · <a href="README.ko.md">한국어</a> · <a href="README.ar.md">العربية</a>

</div>

<table>
  <tr>
    <td width="33%"><a href="https://github.com/nevertoday/xxd-panel-001"><img src="./assets/roster/001.jpg" alt="XXD Panel 001 · ゆらぐ細い黒線・ドライブラシ・古い雑誌の挿絵"></a></td>
    <td width="33%"><a href="https://github.com/nevertoday/xxd-panel-062"><img src="./assets/roster/062.jpg" alt="XXD Panel 062 · ゆがんだ黒の線画・1色の部分着彩・白いメモ帳"></a></td>
    <td width="33%"><a href="https://github.com/nevertoday/xxd-panel-350"><img src="./assets/roster/350.jpg" alt="XXD Panel 350 · ネオンの精霊"></a></td>
  </tr>
</table>

## これは何か

XXD Panel は、写真をポスター、イラスト、壁紙に描き直す AI Skill のシリーズで、番号ごとに 1 つのスタイルがあり、現在 514 個、それぞれ独立しています。`xxd-panel-all` はその総合入口で、Claude Code や Codex など Skills 対応のエージェントで使えます：

- **選ぶ：** 写真やテーマを渡すと、インストール済みのスタイルから 1 つか 3 つを、その写真に合う理由とともに勧めます。
- **比べる：** 同じ写真を複数のスタイルで 1 枚ずつ作り、並べて見比べられます。
- **まとめて作る：** フォルダを渡せば、全部を同じスタイルにも、写真ごとに最適なスタイルにもできます。
- **自分では描かない：** 実際に描くのは番号付きのスタイル Skill です。カタログは選んで渡すだけで、スタイルを混ぜません。

## 3 ステップで始める

**1. カタログと、好きなスタイルをいくつかインストール。** 未インストールのスタイルも紹介・推薦はできますが、画像を作れるのはインストール済みのものだけです：

```bash
npx skills add https://github.com/nevertoday/xxd-panel-all --skill xxd-panel-all
npx skills add https://github.com/nevertoday/xxd-panel-001 --skill xxd-panel-001
```

まとめてインストール：

```bash
for n in 001 062 350; do npx skills add https://github.com/nevertoday/xxd-panel-$n --skill xxd-panel-$n; done
```

インストール後、エージェントのセッションを開き直してください。

**2. エージェントが画像を生成できるか確認。** この Skill 自体は画像モデルを持たず、エージェントの画像生成（GPT Image 2 推奨）を使います。

- Codex は内蔵の画像生成が有効ならそのまま使えます。
- Claude Code など内蔵の画像生成がないエージェントは、OpenAI 互換の画像 API が必要です。5 分ほどで設定できます：[画像生成の設定](#画像生成の設定)。

わからなければそのまま試してください。生成できない場合は、作業を始める前に Skill が止まって知らせます。

**3. 写真を送って、ひとこと：**

> xxd-panel-all で、この写真に合うスタイルを 3 つ、理由つきで勧めて。

選んだら、写真はそのスタイルの Skill に渡され、レイアウト、比率、文字はそちらが質問します。完成品は `~/Desktop/xxd/xxd-panel-NNN/` に保存されます。

## こう言えば OK

パラメータを覚える必要はありません。そのまま伝えてください：

| やりたいこと | こう言う |
|---|---|
| おすすめ | この写真に合うスタイルは？3 つ勧めて理由も |
| 雰囲気で探す | 黒い線で余白の多いスタイルはある？ |
| 用途で探す | スマホの壁紙に向くスタイルは？ |
| 番号を指定 | 062 でこの写真を作って |
| 比較 | 001、062、350 で 1 枚ずつ作って比べたい |
| フォルダ・同じスタイル | このフォルダを全部 014 で上下比較に |
| フォルダ・自動 | このフォルダの写真ごとに最適なスタイルを選んで |
| 前回と同じ | 前回の設定で |

## 全スタイル

全 514 個。各画像はそのスタイルの左右比較サンプル 1 枚です（左が写真、右がデザイン）。クリックするとリポジトリが開き、ほかのサンプルや使い方を見られます。

<!-- xxd-soldier-roster:start -->

<details open>
<summary><strong>001–050</strong></summary>

<table>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-001"><img src="./assets/roster/001.jpg" alt="XXD Panel 001 · ゆらぐ細い黒線・ドライブラシ・古い雑誌の挿絵" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-001"><strong>001</strong> · ゆらぐ細い黒線・ドライブラシ・古い雑誌の挿絵</a><br><sub>写真を、軽やかで紙の質感がある、少し不器用でユーモラスなレトロ調の手描きイラストに仕上げます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-002"><img src="./assets/roster/002.jpg" alt="XXD Panel 002 · 不揃いな色文字・パステルのドライブラシ・絵本の1ページ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-002"><strong>002</strong> · 不揃いな色文字・パステルのドライブラシ・絵本の1ページ</a><br><sub>写真を、バウハウス風の幾何学図形と揺れる輪郭、古い印刷の版ズレを少し効かせたレトロなエディトリアルイラストにします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-003"><img src="./assets/roster/003.jpg" alt="XXD Panel 003 · 黒い有刺鉄線・連続する線画・劇場のプログラム" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-003"><strong>003</strong> · 黒い有刺鉄線・連続する線画・劇場のプログラム</a><br><sub>写真の中の方向、つながり、圧力、転機を、静かで張りつめた数本の連続する黒い線にまとめます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-004"><img src="./assets/roster/004.jpg" alt="XXD Panel 004 · 半分のカラー写真・単色の線画・展示ガイドシート" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-004"><strong>004</strong> · 半分のカラー写真・単色の線画・展示ガイドシート</a><br><sub>実在の街や場所の風景を、精密な細い線と幾何学的なパースですっきりまとめ、保存版の線画ポスターに仕上げます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-005"><img src="./assets/roster/005.jpg" alt="XXD Panel 005 · 暗い地に明るい窓・シルクスクリーンの重ね刷り・穴あき絵本" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-005"><strong>005</strong> · 暗い地に明るい窓・シルクスクリーンの重ね刷り・穴あき絵本</a><br><sub>暗い色の大きな面に囲まれ、肝心な所だけ明るい色がぱっと浮かぶ童話版画に写真をまとめます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-006"><img src="./assets/roster/006.jpg" alt="XXD Panel 006 · 粗い紙の細線画・アクリルのベタ塗り・アートブックの函" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-006"><strong>006</strong> · 粗い紙の細線画・アクリルのベタ塗り・アートブックの函</a><br><sub>写真を小さな被写体1つに凝縮し、余白を広く取った紙面に置いて、アートブックの表紙のように仕上げます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-007"><img src="./assets/roster/007.jpg" alt="XXD Panel 007 · 白紙に細い黒字・ディテール分解・取材ノート" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-007"><strong>007</strong> · 白紙に細い黒字・ディテール分解・取材ノート</a><br><sub>写真を小さな絵と断面図に分解し、手書きの短い言葉でつなぐ1ページの生活観察ノートにします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-008"><img src="./assets/roster/008.jpg" alt="XXD Panel 008 · パステルのアーチ橋・アイソメトリック・謎解きステージ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-008"><strong>008</strong> · パステルのアーチ橋・アイソメトリック・謎解きステージ</a><br><sub>写真の中の人や物語を、モニュメントバレーを思わせる、明るく静かなパステルの不可能空間に変えます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-009"><img src="./assets/roster/009.jpg" alt="XXD Panel 009 · 生成り紙の小さな影・散るハーフトーンドット・番号入り版画" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-009"><strong>009</strong> · 生成り紙の小さな影・散るハーフトーンドット・番号入り版画</a><br><sub>写真をごく小さな一点に縮めて広い紙面に置き、密から疎へ散るハーフトーンドットで距離と空気を刷り出します。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-010"><img src="./assets/roster/010.jpg" alt="XXD Panel 010 · 白抜き黒シルエット・クレヨンのかすれ塗り・絵本の章扉" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-010"><strong>010</strong> · 白抜き黒シルエット・クレヨンのかすれ塗り・絵本の章扉</a><br><sub>写真を、白に近い紙に太い黒クレヨンで塗った絵本風のシルエットに、黒と白だけでまとめます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-011"><img src="./assets/roster/011.jpg" alt="XXD Panel 011 · たゆたう黒線・1点アクセント・文芸映画のオープニング" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-011"><strong>011</strong> · たゆたう黒線・1点アクセント・文芸映画のオープニング</a><br><sub>写真を、途切れない1本の細い黒線に凝縮し、意味のある色を1点だけ残した、ゆっくり見つめられる線画です。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-012"><img src="./assets/roster/012.jpg" alt="XXD Panel 012 · 単色の線の陰影・幾何学グリッド構図・測量図面" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-012"><strong>012</strong> · 単色の線の陰影・幾何学グリッド構図・測量図面</a><br><sub>単色の線が高密度に重なり合って写真の被写体を描き出し、外側へ幾何学的な細線が秩序だって広がります。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-013"><img src="./assets/roster/013.jpg" alt="XXD Panel 013 · ギザギザ縁の淡彩・見えないグリッド組版・旅の半券" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-013"><strong>013</strong> · ギザギザ縁の淡彩・見えないグリッド組版・旅の半券</a><br><sub>写真を、左が水彩で右が半券の、大切に取っておいた旅のチケットのような1枚に収めます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-014"><img src="./assets/roster/014.jpg" alt="XXD Panel 014 · 折り目のある大きな文字・立体折り紙・展示室のジオラマ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-014"><strong>014</strong> · 折り目のある大きな文字・立体折り紙・展示室のジオラマ</a><br><sub>写真を、折り目や切り口、紙の繊維まで見える現代の折り紙彫刻に再構成します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-015"><img src="./assets/roster/015.jpg" alt="XXD Panel 015 · ベタ塗りの幾何学面・エディトリアル組版・展覧会図録" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-015"><strong>015</strong> · ベタ塗りの幾何学面・エディトリアル組版・展覧会図録</a><br><sub>写真を分解して要素を絞り込み、いくつかの幾何学面に組み直し、端正に組まれたエディトリアル風の小さな注記を添えてアートブックの1ページのように仕上げます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-016"><img src="./assets/roster/016.jpg" alt="XXD Panel 016 · うねるインク粒・単色シルクスクリーン・気象観測図" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-016"><strong>016</strong> · うねるインク粒・単色シルクスクリーン・気象観測図</a><br><sub>写真の中で本当に起きていることを、ごく小さな主役と、そのまわりをめぐる1つの動きに凝縮します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-017"><img src="./assets/roster/017.jpg" alt="XXD Panel 017 · 太い黒の手描き線・ベタ塗り・散歩の小冊子" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-017"><strong>017</strong> · 太い黒の手描き線・ベタ塗り・散歩の小冊子</a><br><sub>ざらついた黒の輪郭線と明るいベタ塗りで、写真を韓国風の素朴なエディトリアルイラストに仕上げます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-018"><img src="./assets/roster/018.jpg" alt="XXD Panel 018 · マットな色面・重ね切り紙・ショーウィンドウの小舞台" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-018"><strong>018</strong> · マットな色面・重ね切り紙・ショーウィンドウの小舞台</a><br><sub>切り紙の主役1つと、手前・真ん中・奥に何層か重ねた紙片、精密な小さな文字組みで、写真を手作りの重ね切り紙に作り直します。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-019"><img src="./assets/roster/019.jpg" alt="XXD Panel 019 · 太字の大見出し・色数を絞ったベタ塗り・昔の宣伝ポスター" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-019"><strong>019</strong> · 太字の大見出し・色数を絞ったベタ塗り・昔の宣伝ポスター</a><br><sub>写真の主体と周囲の関係を、元の姿がわかるレトロモダニズムのグラフィックイラストに再構成します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-020"><img src="./assets/roster/020.jpg" alt="XXD Panel 020 · 斜めの絵具の島・パレットナイフの厚塗り・荒目紙のレリーフ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-020"><strong>020</strong> · 斜めの絵具の島・パレットナイフの厚塗り・荒目紙のレリーフ</a><br><sub>写真の被写体と物語を、厚塗りの絵具の塊から立ち上がる、手で触れられそうな立体ミニチュアのシーンに仕上げます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-021"><img src="./assets/roster/021.jpg" alt="XXD Panel 021 · 黒ベタと墨線・枠からはみ出す構図・映画の絵コンテ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-021"><strong>021</strong> · 黒ベタと墨線・枠からはみ出す構図・映画の絵コンテ</a><br><sub>写真の主役が純黒の矩形から身を乗り出す様子を、震える黒い線と白抜きで、色は白黒とグレーだけに絞って描きます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-022"><img src="./assets/roster/022.jpg" alt="XXD Panel 022 · 真っ黒な四角・枠からはみ出す構図・コラム挿絵の原稿" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-022"><strong>022</strong> · 真っ黒な四角・枠からはみ出す構図・コラム挿絵の原稿</a><br><sub>写真の被写体をなめらかな線画で描いて真っ黒な長方形からはみ出させ、いちばん大事な1か所だけに色を差します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-023"><img src="./assets/roster/023.jpg" alt="XXD Panel 023 · 飾り窓に重なる枝影・拡散光のソフトフォーカス・庭園の壁" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-023"><strong>023</strong> · 飾り窓に重なる枝影・拡散光のソフトフォーカス・庭園の壁</a><br><sub>被写体に合わせて選んだ中国の飾り窓に写真を収め、窓格子越しの日差しが淡い色の壁に落ちたような1枚にします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-024"><img src="./assets/roster/024.jpg" alt="XXD Panel 024 · 淡色の細長い帯・枠からはみ出す構図・ブランドカタログ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-024"><strong>024</strong> · 淡色の細長い帯・枠からはみ出す構図・ブランドカタログ</a><br><sub>写真の中のリアルな被写体が淡色の細長い幾何学的な窓からはみ出す、ミニマルで洗練された商業ポスターに仕上げます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-025"><img src="./assets/roster/025.jpg" alt="XXD Panel 025 · パステルカラーのシルエット・白抜きの図柄・美術展チケット" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-025"><strong>025</strong> · パステルカラーのシルエット・白抜きの図柄・美術展チケット</a><br><sub>写真を、ひと目で被写体が見え、よく見ると隠れたもう1つの絵が見つかるモランディ風くすみカラーのシルクスクリーン版画にします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-026"><img src="./assets/roster/026.jpg" alt="XXD Panel 026 · 浮き上がる砂色の面・浅いエンボス・ギャラリーポスター" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-026"><strong>026</strong> · 浮き上がる砂色の面・浅いエンボス・ギャラリーポスター</a><br><sub>写真に写ったものを、静かで穏やか、それでいて一目でそれとわかる幾何学の秩序に整えます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-027"><img src="./assets/roster/027.jpg" alt="XXD Panel 027 · 乳白の浮き模様・厚紙の浅浮彫り・金箔押しの記念封筒" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-027"><strong>027</strong> · 乳白の浮き模様・厚紙の浅浮彫り・金箔押しの記念封筒</a><br><sub>写真を、厚手の乳白色の紙に型押しした東洋の博物館風の浅浮彫りに仕上げ、要所にだけマットゴールドを少し添えます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-028"><img src="./assets/roster/028.jpg" alt="XXD Panel 028 · 厚みのある四角い台座・アイソメトリック・卓上ミニジオラマ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-028"><strong>028</strong> · 厚みのある四角い台座・アイソメトリック・卓上ミニジオラマ</a><br><sub>写真を、元の配色で描いたアイソメトリックのミニチュア模型として、小さな建築ジオラマのように紙の上に収めます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-029"><img src="./assets/roster/029.jpg" alt="XXD Panel 029 · 粗い紙に生成りの輪郭・ワックスパステル・試し描き用紙" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-029"><strong>029</strong> · 粗い紙に生成りの輪郭・ワックスパステル・試し描き用紙</a><br><sub>写真を、横長で低彩度の色面1つの上にワックスパステルでゆったり描き、さらりと手書きした短いフレーズを添えます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-030"><img src="./assets/roster/030.jpg" alt="XXD Panel 030 · ドライフラワーと枯れ枝・色面からはみ出す構図・標本台紙" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-030"><strong>030</strong> · ドライフラワーと枯れ枝・色面からはみ出す構図・標本台紙</a><br><sub>本物の葉、花びら、小枝、果実、種、草の茎、樹皮を使い、写真の被写体を組み直します。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-031"><img src="./assets/roster/031.jpg" alt="XXD Panel 031 · かすれた大きな円・ドライブラシのシルクスクリーン・拓本" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-031"><strong>031</strong> · かすれた大きな円・ドライブラシのシルクスクリーン・拓本</a><br><sub>まず写真の奥にある意味を読み取り、幾何学的にきっちり整った、拓本のようにざらついた1つの中心モチーフにまとめます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-032"><img src="./assets/roster/032.jpg" alt="XXD Panel 032 · シルエット入りの文字・図と文字の一体化・宝石箱の内張り" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-032"><strong>032</strong> · シルエット入りの文字・図と文字の一体化・宝石箱の内張り</a><br><sub>写真の被写体を象徴する特徴を、オリジナルのワードマークの文字構造に組み込みます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-033"><img src="./assets/roster/033.jpg" alt="XXD Panel 033 · 主役と重なる特大見出し・ちぎり紙コラージュ・特集号" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-033"><strong>033</strong> · 主役と重なる特大見出し・ちぎり紙コラージュ・特集号</a><br><sub>1枚の写真を、色鮮やかで深みがあり、重なりがはっきりした現代的な雑誌表紙のコラージュにします。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-034"><img src="./assets/roster/034.jpg" alt="XXD Panel 034 · かすれた消しゴムはんこ・特色の重ね刷り・採集ラベル" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-034"><strong>034</strong> · かすれた消しゴムはんこ・特色の重ね刷り・採集ラベル</a><br><sub>写真を1つの小さな多色消しゴムはんこに落とし込み、フィールドノートのような静かな注釈を添えます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-035"><img src="./assets/roster/035.jpg" alt="XXD Panel 035 · 鮮やかなブロック・ボクセルの組み立て・アートトイの箱" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-035"><strong>035</strong> · 鮮やかなブロック・ボクセルの組み立て・アートトイの箱</a><br><sub>写真の主役を、鮮やかで一目でそれと分かるボクセルブロックのコレクションアイテムに組み立てます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-036"><img src="./assets/roster/036.jpg" alt="XXD Panel 036 · 淡い水彩のにじみ・連続線画・花屋のメッセージカード" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-036"><strong>036</strong> · 淡い水彩のにじみ・連続線画・花屋のメッセージカード</a><br><sub>写真に写るつながりを数本の細い連続線で描き、透明感のある色を紙の上でゆっくり漂わせます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-037"><img src="./assets/roster/037.jpg" alt="XXD Panel 037 · 白い縁と金線・エナメルの色入れ・トートのピンバッジ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-037"><strong>037</strong> · 白い縁と金線・エナメルの色入れ・トートのピンバッジ</a><br><sub>旅の写真を、コレクションしたくなる金線入りエナメルのバッジ1個に仕上げます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-038"><img src="./assets/roster/038.jpg" alt="XXD Panel 038 · ほつれ縁チェック布・パッチワークアップリケ・綿麻ハンカチ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-038"><strong>038</strong> · ほつれ縁チェック布・パッチワークアップリケ・綿麻ハンカチ</a><br><sub>写真と、言葉にされない気持ちを、温かな手作りのパッチワークアップリケに縫い上げます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-039"><img src="./assets/roster/039.jpg" alt="XXD Panel 039 · 尾を引く糸・ロングアンドショートステッチ・絹張りの刺繍枠" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-039"><strong>039</strong> · 尾を引く糸・ロングアンドショートステッチ・絹張りの刺繍枠</a><br><sub>写真からいちばん残したいモチーフを1つだけ選び、軽やかな光沢のある絹地に刺繍します。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-040"><img src="./assets/roster/040.jpg" alt="XXD Panel 040 · 黒線の小人・写真と手描きのコラージュ・1コマ漫画" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-040"><strong>040</strong> · 黒線の小人・写真と手描きのコラージュ・1コマ漫画</a><br><sub>写真の中でいちばん印象に残るリアルな被写体を残し、まわりで何人かの黒線の小人が小さな芝居を演じます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-041"><img src="./assets/roster/041.jpg" alt="XXD Panel 041 · オフホワイトの立体・アイソメトリック・発明家のノート" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-041"><strong>041</strong> · オフホワイトの立体・アイソメトリック・発明家のノート</a><br><sub>写真の主役と、テーマを表す1つの比喩的なモチーフを写真から取り出し、透明感のあるアイソメトリックのスタディ図として組み立てます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-042"><img src="./assets/roster/042.jpg" alt="XXD Panel 042 · 宙に浮く層・アイソメトリック分解図・上製本のカラー図版" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-042"><strong>042</strong> · 宙に浮く層・アイソメトリック分解図・上製本のカラー図版</a><br><sub>写真の被写体を実際の構造に沿って層ごとに分解し、組み直せる水彩の図版に仕上げます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-043"><img src="./assets/roster/043.jpg" alt="XXD Panel 043 · 白い石鹸の泡・正面からの平面撮影・暗室の現像バット" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-043"><strong>043</strong> · 白い石鹸の泡・正面からの平面撮影・暗室の現像バット</a><br><sub>本物の白い石鹸の泡で、暗く濡れた平面に写真の被写体を描き直します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-044"><img src="./assets/roster/044.jpg" alt="XXD Panel 044 · しわ金箔のシルエット・型押し加工・黒紙のバーメニュー" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-044"><strong>044</strong> · しわ金箔のシルエット・型押し加工・黒紙のバーメニュー</a><br><sub>写真の被写体の核となる形を、暗い地の上に薄い純金の層として型押しします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-045"><img src="./assets/roster/045.jpg" alt="XXD Panel 045 · 淡い角丸の積み木・アイソメトリック再構成・箱庭" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-045"><strong>045</strong> · 淡い角丸の積み木・アイソメトリック再構成・箱庭</a><br><sub>写真の被写体を、角が丸くて触れたくなる、やさしい色の積み木の彫刻に組み直します。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-046"><img src="./assets/roster/046.jpg" alt="XXD Panel 046 · 晴れ色の島・パレットナイフの厚塗り・デコレーションケーキ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-046"><strong>046</strong> · 晴れ色の島・パレットナイフの厚塗り・デコレーションケーキ</a><br><sub>写真を、明るく生き生きとした、絵具の厚みまで伝わる厚塗りのミニチュア風景に作り変えます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-047"><img src="./assets/roster/047.jpg" alt="XXD Panel 047 · 盛り上がる絵具の島・アイソメトリック・名所のミニチュア" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-047"><strong>047</strong> · 盛り上がる絵具の島・アイソメトリック・名所のミニチュア</a><br><sub>写真の主役を精巧なアイソメトリックのミニチュアにして、息づく厚塗りの色面に立たせます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-048"><img src="./assets/roster/048.jpg" alt="XXD Panel 048 · 半透明の外装・カットアウェイ図・特許図面" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-048"><strong>048</strong> · 半透明の外装・カットアウェイ図・特許図面</a><br><sub>写真の主役を半透明にして、構造の成り立ちをクリアな設計図に描き起こします。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-049"><img src="./assets/roster/049.jpg" alt="XXD Panel 049 · 淡い色のかすれ刷り・多色木版画・綿のティータオル" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-049"><strong>049</strong> · 淡い色のかすれ刷り・多色木版画・綿のティータオル</a><br><sub>写真のいちばん心に残る部分を、爽やかで柔らかい、色数を絞った木版画に刷り上げます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-050"><img src="./assets/roster/050.jpg" alt="XXD Panel 050 · ミストブルーの晴天・ベクターのベタ塗り・クリアファイル" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-050"><strong>050</strong> · ミストブルーの晴天・ベクターのベタ塗り・クリアファイル</a><br><sub>どの写真も、その1枚に合わせてミストブルーのミニマルな旅ポスターに描き上げます。</sub></td>
  </tr>
</table>

</details>

<details>
<summary><strong>051–100</strong></summary>

<table>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-051"><img src="./assets/roster/051.jpg" alt="XXD Panel 051 · 宙に浮く薄板・多層ペーパークラフト・壁掛けの小棚" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-051"><strong>051</strong> · 宙に浮く薄板・多層ペーパークラフト・壁掛けの小棚</a><br><sub>写真の被写体を、軽やかで手触りのある手作りのミニチュアペーパークラフトにします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-052"><img src="./assets/roster/052.jpg" alt="XXD Panel 052 · 影つきの厚紙・多層ペーパークラフト・立体フレーム" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-052"><strong>052</strong> · 影つきの厚紙・多層ペーパークラフト・立体フレーム</a><br><sub>写真の世界を手作りペーパークラフトのミニチュアにして、細長い風景の帯の上にそっと浮かべます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-053"><img src="./assets/roster/053.jpg" alt="XXD Panel 053 · 描きかけの細いペン線・部分着彩・旅の手帳" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-053"><strong>053</strong> · 描きかけの細いペン線・部分着彩・旅の手帳</a><br><sub>観察しながら引くペン線と、ほんの少しの淡彩で写真の場面を描き留め、ちょうどいいところで筆を止めます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-054"><img src="./assets/roster/054.jpg" alt="XXD Panel 054 · 厚い白フチのかけら・切り紙コラージュ・机のガラス板" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-054"><strong>054</strong> · 厚い白フチのかけら・切り紙コラージュ・机のガラス板</a><br><sub>1つの思い出を、メインビジュアル1枚と、ステッカーにした大小6つのかけらに分けます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-055"><img src="./assets/roster/055.jpg" alt="XXD Panel 055 · 淡い青と桃色・パレットナイフの厚塗り・枠なしキャンバス画" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-055"><strong>055</strong> · 淡い青と桃色・パレットナイフの厚塗り・枠なしキャンバス画</a><br><sub>写真に写るひとすじの光、1つの動き、空間のつながりを、やわらかな1枚の絵に仕上げます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-056"><img src="./assets/roster/056.jpg" alt="XXD Panel 056 · アプリコットとブルーグレー・ガッシュ・レコード封入カード" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-056"><strong>056</strong> · アプリコットとブルーグレー・ガッシュ・レコード封入カード</a><br><sub>写真から核となるモチーフを1つだけ残し、大きな余白の中で、素朴なタッチに暖色・寒色の対比を効かせて描き直します。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-057"><img src="./assets/roster/057.jpg" alt="XXD Panel 057 · 階段状の色マス・軸線グリッド配置・街区計画図" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-057"><strong>057</strong> · 階段状の色マス・軸線グリッド配置・街区計画図</a><br><sub>幾何学的な色面と整ったモザイクで、写真を静かで温かな現代コラージュに組み直します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-058"><img src="./assets/roster/058.jpg" alt="XXD Panel 058 · ミストブルーのアーチ・建築の軸線構図・夢の図面" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-058"><strong>058</strong> · ミストブルーのアーチ・建築の軸線構図・夢の図面</a><br><sub>写真の行間を読み取り、厳密な幾何学で詩情あるコンセプチュアルな風景を組み立てます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-059"><img src="./assets/roster/059.jpg" alt="XXD Panel 059 · 淡い水色とピンクの空・ガッシュ・おやすみ前の絵本" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-059"><strong>059</strong> · 淡い水色とピンクの空・ガッシュ・おやすみ前の絵本</a><br><sub>写真の中で語られていない物語を、温かく無邪気で、気の利いた寓話のような絵本の1ページに描きます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-060"><img src="./assets/roster/060.jpg" alt="XXD Panel 060 · 半分ほどける黒影・まばらに散る粗い網点・哲学書の帯" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-060"><strong>060</strong> · 半分ほどける黒影・まばらに散る粗い網点・哲学書の帯</a><br><sub>写真を1〜3個の黒い形に絞り、大きな余白を取って、静かな余韻の残る思索の1ページに仕立てます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-061"><img src="./assets/roster/061.jpg" alt="XXD Panel 061 · 淡彩の断片・即興レイアウト・気分のスクラップ帳" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-061"><strong>061</strong> · 淡彩の断片・即興レイアウト・気分のスクラップ帳</a><br><sub>写真をいくつかの断片に分け、互いに響き合う視覚的な記憶として紙面に散りばめます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-062"><img src="./assets/roster/062.jpg" alt="XXD Panel 062 · ゆがんだ黒の線画・1色の部分着彩・白いメモ帳" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-062"><strong>062</strong> · ゆがんだ黒の線画・1色の部分着彩・白いメモ帳</a><br><sub>素朴な黒い線と元の写真から取った1色だけで、いちばん覚えておきたい瞬間を描きます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-063"><img src="./assets/roster/063.jpg" alt="XXD Panel 063 · 階段状の淡い色面・部分的なピクセルずれ・セーターの編み図" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-063"><strong>063</strong> · 階段状の淡い色面・部分的なピクセルずれ・セーターの編み図</a><br><sub>写真を組み直して、ピクセル状の大きな輪郭といくつかの柔らかな色面の間に、小さなメタファーをつくります。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-064"><img src="./assets/roster/064.jpg" alt="XXD Panel 064 · 毛羽立つ古い紙片・ちぎり紙のコラージュ・押し花の標本帳" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-064"><strong>064</strong> · 毛羽立つ古い紙片・ちぎり紙のコラージュ・押し花の標本帳</a><br><sub>写真を、歳月を感じる古い紙のコラージュで、静かでところどころ欠けた、アーカイブの1ページにします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-065"><img src="./assets/roster/065.jpg" alt="XXD Panel 065 · 斜めの小さな活字・手描きの版ズレ・書店の選書カード" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-065"><strong>065</strong> · 斜めの小さな活字・手描きの版ズレ・書店の選書カード</a><br><sub>黒い線で骨格を描き、写真から取った2色の線を版ズレのように重ねる手描きの線画です。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-066"><img src="./assets/roster/066.jpg" alt="XXD Panel 066 · 歪んだ線と一言・低彩度のベタ塗り・白い紙の日めくり" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-066"><strong>066</strong> · 歪んだ線と一言・低彩度のベタ塗り・白い紙の日めくり</a><br><sub>ゆるい黒線とやわらかなベタ塗りで、写真に写った動きや関係を無邪気な小さな物語に描き直します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-067"><img src="./assets/roster/067.jpg" alt="XXD Panel 067 · 赤青クレヨン画・ゆらぐ手描きスケッチ・持ち歩き観察ノート" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-067"><strong>067</strong> · 赤青クレヨン画・ゆらぐ手描きスケッチ・持ち歩き観察ノート</a><br><sub>赤と青のクレヨン2色だけで、写真のおもしろい一瞬を自分だけの観察ノート1ページに描き留めます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-068"><img src="./assets/roster/068.jpg" alt="XXD Panel 068 · 淡彩と赤い印・余白を活かした構図・宣紙の便箋" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-068"><strong>068</strong> · 淡彩と赤い印・余白を活かした構図・宣紙の便箋</a><br><sub>のびやかな墨の線と淡彩、広い余白で、東洋の視点から写真を描き直します。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-069"><img src="./assets/roster/069.jpg" alt="XXD Panel 069 · 鮮やかな斜め帯・幅広刷毛のドライブラシ・服の新作ポスター" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-069"><strong>069</strong> · 鮮やかな斜め帯・幅広刷毛のドライブラシ・服の新作ポスター</a><br><sub>幅広刷毛を数回大きく走らせてつくった色の窓から、写真の被写体が鮮やかな色をまとって外へ踏み出します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-070"><img src="./assets/roster/070.jpg" alt="XXD Panel 070 · 鮮やかな太い筆あと・ガッシュの厚塗り・手描きのミニカード" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-070"><strong>070</strong> · 鮮やかな太い筆あと・ガッシュの厚塗り・手描きのミニカード</a><br><sub>写真の主役を小さく明るい島として描き、広いウォームホワイトの余白にそっと置きます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-071"><img src="./assets/roster/071.jpg" alt="XXD Panel 071 · 斜めの手書き文字・パステルのかすれ塗り・花の種の紙袋" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-071"><strong>071</strong> · 斜めの手書き文字・パステルのかすれ塗り・花の種の紙袋</a><br><sub>写真を、白に近い紙面に浮かぶパステル調の記憶のかけらに変え、力の抜けた手書きで詩の一節を添えます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-072"><img src="./assets/roster/072.jpg" alt="XXD Panel 072 · 淡く澄んだ色面・部分ソフトフォーカス・すりガラス窓" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-072"><strong>072</strong> · 淡く澄んだ色面・部分ソフトフォーカス・すりガラス窓</a><br><sub>写真を、くっきりした部分とかすんだ部分が混ざる明るいすりガラスの幾何学図形に抽象化します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-073"><img src="./assets/roster/073.jpg" alt="XXD Panel 073 · 細密な足場・アイソメトリック・ミニチュア工事現場模型" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-073"><strong>073</strong> · 細密な足場・アイソメトリック・ミニチュア工事現場模型</a><br><sub>写真を、足場に囲まれ、断面を見せるアイソメトリックのミニチュア建築模型に作り直します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-074"><img src="./assets/roster/074.jpg" alt="XXD Panel 074 · 大きな角丸の四角・マットな擬似立体・石膏アロマストーン" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-074"><strong>074</strong> · 大きな角丸の四角・マットな擬似立体・石膏アロマストーン</a><br><sub>写真の主体と雰囲気を、正面向きでマットな、立体感と重なりのある角丸の四角いアイコン1つに凝縮します。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-075"><img src="./assets/roster/075.jpg" alt="XXD Panel 075 · 不規則な淡彩・黒クレヨンのスケッチ・クローゼットのサシェ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-075"><strong>075</strong> · 不規則な淡彩・黒クレヨンのスケッチ・クローゼットのサシェ</a><br><sub>アイボリーの手漉き紙に濃い色のクレヨンで、写真の中でいちばん記憶にとどめたいひと筆を残します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-076"><img src="./assets/roster/076.jpg" alt="XXD Panel 076 · 明るいクレヨンの色面・重ね線のスケッチ・詩集のカバー" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-076"><strong>076</strong> · 明るいクレヨンの色面・重ね線のスケッチ・詩集のカバー</a><br><sub>粗い濃色クレヨンと明るいマカロンカラーの色面で、写真を人の温もりのある旅の記憶へと描き替えます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-077"><img src="./assets/roster/077.jpg" alt="XXD Panel 077 · マカロン色の厚紙・紙の立体コラージュ・雑貨屋の飾り絵" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-077"><strong>077</strong> · マカロン色の厚紙・紙の立体コラージュ・雑貨屋の飾り絵</a><br><sub>紙の重なりと柔らかな影、英文の組版で、写真を旅雑誌の1ページのような紙の立体コラージュに仕上げます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-078"><img src="./assets/roster/078.jpg" alt="XXD Panel 078 · シャンパンゴールドの細線・活版の深押し・香水のギフト箱" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-078"><strong>078</strong> · シャンパンゴールドの細線・活版の深押し・香水のギフト箱</a><br><sub>写真のいちばん大事な輪郭を細線で描き、暖かみのあるアイボリーのコットン紙にシャンパンゴールドの箔を深く押し込みます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-079"><img src="./assets/roster/079.jpg" alt="XXD Panel 079 · はみ出す細いインク線・ペンと淡彩・雑誌のレイアウト稿" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-079"><strong>079</strong> · はみ出す細いインク線・ペンと淡彩・雑誌のレイアウト稿</a><br><sub>幾何学的な直線と自由なインク線、数か所の淡彩で、写真をその場で描いている途中のような1枚のスケッチにします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-080"><img src="./assets/roster/080.jpg" alt="XXD Panel 080 · 大きな色面・デジタルガッシュのベタ塗り・キッチンポスター" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-080"><strong>080</strong> · 大きな色面・デジタルガッシュのベタ塗り・キッチンポスター</a><br><sub>やわらかな有機的フォルムとボタニカルカラーのガッシュで、写真の空気感と小さな比喩を広い余白に収めます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-081"><img src="./assets/roster/081.jpg" alt="XXD Panel 081 · 鮮やかな細い色線・リソグラフ印刷・店のランチョンマット" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-081"><strong>081</strong> · 鮮やかな細い色線・リソグラフ印刷・店のランチョンマット</a><br><sub>写真の2〜4色で一定の太さの線画を描き、色数を絞った印刷で自分だけの記念ポスターに仕上げます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-082"><img src="./assets/roster/082.jpg" alt="XXD Panel 082 · 水彩雲にのる四角い台・アイソメトリック・手描きゲーム盤" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-082"><strong>082</strong> · 水彩雲にのる四角い台・アイソメトリック・手描きゲーム盤</a><br><sub>写真の主役が1つだけ、不規則な水彩の色面から素朴な立体になって立ち上がります。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-083"><img src="./assets/roster/083.jpg" alt="XXD Panel 083 · クレヨンのへんてこキャラ・ヘタウマ落書き・ドリップバッグ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-083"><strong>083</strong> · クレヨンのへんてこキャラ・ヘタウマ落書き・ドリップバッグ</a><br><sub>写真の主役を1つだけ残し、いちばん笑える持ち味を生かして、わざと不格好にぎこちなく描きますが、元のものはひと目でわかります。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-084"><img src="./assets/roster/084.jpg" alt="XXD Panel 084 · 軽やかな墨の細線・疎密の点描・ハーブティーの缶" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-084"><strong>084</strong> · 軽やかな墨の細線・疎密の点描・ハーブティーの缶</a><br><sub>幾何学的な細線と疎密の異なる小さな点で、写真を静かな街のエッセイのように描きます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-085"><img src="./assets/roster/085.jpg" alt="XXD Panel 085 · フェルトと紙片・手作りミニチュア造形・コマ撮りの小舞台" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-085"><strong>085</strong> · フェルトと紙片・手作りミニチュア造形・コマ撮りの小舞台</a><br><sub>写真をもとに、粘土、フェルト、手切りの紙、ひもを使って、広い余白に手作りの小舞台を組み立てます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-086"><img src="./assets/roster/086.jpg" alt="XXD Panel 086 · かすれた太字・色数を絞ったシルクスクリーン・街角の貼り紙" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-086"><strong>086</strong> · かすれた太字・色数を絞ったシルクスクリーン・街角の貼り紙</a><br><sub>写真から大事な情報を3〜5つだけ残し、余白が主役の、色数を絞ったシルクスクリーン版画に刷り上げます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-087"><img src="./assets/roster/087.jpg" alt="XXD Panel 087 · 朱赤の幾何学ネット・ノードマッピング・糸かけアート" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-087"><strong>087</strong> · 朱赤の幾何学ネット・ノードマッピング・糸かけアート</a><br><sub>写真を1つ1つの画鋲に分解し、朱赤の綿糸でつないで、関係性が見える1枚の地図にします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-088"><img src="./assets/roster/088.jpg" alt="XXD Panel 088 · 文字の断片と点で組む形・脱構築タイポグラフィ・活字見本" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-088"><strong>088</strong> · 文字の断片と点で組む形・脱構築タイポグラフィ・活字見本</a><br><sub>文字、句読点や記号、ドットマトリクスで写真の主役を組み上げます。遠くから見れば絵、近づくとすべて文字です。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-089"><img src="./assets/roster/089.jpg" alt="XXD Panel 089 · 色鉛筆の小物・散らし構図・持ち歩きスケッチブック" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-089"><strong>089</strong> · 色鉛筆の小物・散らし構図・持ち歩きスケッチブック</a><br><sub>写真を1つの主役といくつかの暮らしの小物に分け、力の抜けた自分の手帳の1ページに並べます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-090"><img src="./assets/roster/090.jpg" alt="XXD Panel 090 · 紙いっぱいの軌道と破線・図式的抽象・研究ノート" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-090"><strong>090</strong> · 紙いっぱいの軌道と破線・図式的抽象・研究ノート</a><br><sub>写真に写ったものを描くのではなく、その背後にある関係や意味を視覚的な思考マップとして描きます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-091"><img src="./assets/roster/091.jpg" alt="XXD Panel 091 · 単色の青鉛筆・クロスハッチング・ポケットスケッチブック" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-091"><strong>091</strong> · 単色の青鉛筆・クロスハッチング・ポケットスケッチブック</a><br><sub>青鉛筆1本だけで写真を描き直し、十分に観察したら筆を止める旅のスケッチ1ページに仕上げます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-092"><img src="./assets/roster/092.jpg" alt="XXD Panel 092 · 黒インクの影の塊・クロスハッチング・文芸欄の挿絵" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-092"><strong>092</strong> · 黒インクの影の塊・クロスハッチング・文芸欄の挿絵</a><br><sub>写真を、ゆるい輪郭線とさまざまなハッチング、大きな余白のモノクロペン線画にします。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-093"><img src="./assets/roster/093.jpg" alt="XXD Panel 093 · 対比色の幾何形・マットガッシュのベタ塗り・アートパズル箱" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-093"><strong>093</strong> · 対比色の幾何形・マットガッシュのベタ塗り・アートパズル箱</a><br><sub>写真を、明るくマットで、縁に少し手仕事感が残るモダニズムの幾何学的な色面に圧縮します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-094"><img src="./assets/roster/094.jpg" alt="XXD Panel 094 · 隅飾りの細枠・2色の重ね刷り・古書の口絵" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-094"><strong>094</strong> · 隅飾りの細枠・2色の重ね刷り・古書の口絵</a><br><sub>写真を、細い墨線と1色の特色、大きな余白が映える古書の口絵に仕立てます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-095"><img src="./assets/roster/095.jpg" alt="XXD Panel 095 · 黒線に赤の印・特色の図解線画・部品カタログ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-095"><strong>095</strong> · 黒線に赤の印・特色の図解線画・部品カタログ</a><br><sub>黒い技術細線と赤い特色印刷、いくつかの小さな図解で、写真に写るものをわかりやすく説明します。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-096"><img src="./assets/roster/096.jpg" alt="XXD Panel 096 · 色紙に黒インク・ペンのクロスハッチング・無線の交信証" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-096"><strong>096</strong> · 色紙に黒インク・ペンのクロスハッチング・無線の交信証</a><br><sub>写真を、実際にタイプされ、コピーされ、投函されたような古いQSLカードに仕立てます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-097"><img src="./assets/roster/097.jpg" alt="XXD Panel 097 · ゆがんだ文字と黒線・2色の特色印刷・古い通販の注文書" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-097"><strong>097</strong> · ゆがんだ文字と黒線・2色の特色印刷・古い通販の注文書</a><br><sub>写真を、役に立ってちょっと笑える、昔の説明カードみたいな2色刷りの図解にします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-098"><img src="./assets/roster/098.jpg" alt="XXD Panel 098 · 澄んだ水彩の色面・ゆるい墨線・手描きのプロフィール帳" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-098"><strong>098</strong> · 澄んだ水彩の色面・ゆるい墨線・手描きのプロフィール帳</a><br><sub>写真を、明るくのびのびとした、わざと不完全な絵本の1ページに描き直します。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-099"><img src="./assets/roster/099.jpg" alt="XXD Panel 099 · 網点の太字・太線のベタ塗り・クラフトビール缶のラベル" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-099"><strong>099</strong> · 網点の太字・太線のベタ塗り・クラフトビール缶のラベル</a><br><sub>写真の主役を覚えやすいマスコットにデザインし、背景に特大の文字を1行添えます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-100"><img src="./assets/roster/100.jpg" alt="XXD Panel 100 · 鮮やかな色面・オイルパステルのかすれ塗り・布トート" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-100"><strong>100</strong> · 鮮やかな色面・オイルパステルのかすれ塗り・布トート</a><br><sub>写真を、クレヨンのざらりとした質感と暮らしの気配が漂う、素朴な民芸の小さな物語に仕立てます。</sub></td>
  </tr>
</table>

</details>

<details>
<summary><strong>101–150</strong></summary>

<table>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-101"><img src="./assets/roster/101.jpg" alt="XXD Panel 101 · 9つのモチーフ・クレヨンの落書き・手帳の1ページ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-101"><strong>101</strong> · 9つのモチーフ・クレヨンの落書き・手帳の1ページ</a><br><sub>1枚の写真を、覚えておきたい小さな落書き9つに分け、自分だけの手帳の1ページに並べます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-102"><img src="./assets/roster/102.jpg" alt="XXD Panel 102 · 大きな英字・幾何学的な平面化・映画祭のキービジュアル" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-102"><strong>102</strong> · 大きな英字・幾何学的な平面化・映画祭のキービジュアル</a><br><sub>写真を、透明感と静けさ、ほのかな生命感を備えた幾何学図形へと磨き上げます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-103"><img src="./assets/roster/103.jpg" alt="XXD Panel 103 · 毛羽立つ色面・切り紙コラージュ・ストリートポスター" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-103"><strong>103</strong> · 毛羽立つ色面・切り紙コラージュ・ストリートポスター</a><br><sub>写真を鮮やかな大きな色面とざらついた手描きの線に分け、組み直して抽象画に仕立てます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-104"><img src="./assets/roster/104.jpg" alt="XXD Panel 104 · 明るい弧線・ハーフトーン印刷・自主制作のジン" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-104"><strong>104</strong> · 明るい弧線・ハーフトーン印刷・自主制作のジン</a><br><sub>写真を網点で形にし、数本の色の線を加えて、静かな余白を残します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-105"><img src="./assets/roster/105.jpg" alt="XXD Panel 105 · 毛羽立つ色紙片・リソグラフ印刷・幼稚園の壁新聞" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-105"><strong>105</strong> · 毛羽立つ色紙片・リソグラフ印刷・幼稚園の壁新聞</a><br><sub>写真の中からいちばん美しい一瞬だけを選び、静かなミニマルな紙のコラージュに仕上げます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-106"><img src="./assets/roster/106.jpg" alt="XXD Panel 106 · パステル格子・色数を絞ったピクセル・クロスステッチ図案" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-106"><strong>106</strong> · パステル格子・色数を絞ったピクセル・クロスステッチ図案</a><br><sub>写真を見分ける手がかりになる形2、3個だけに絞り、やわらかなパステルのピクセルで記憶し直します。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-107"><img src="./assets/roster/107.jpg" alt="XXD Panel 107 · 文に混ざる淡い色面・言葉を絵に置き換え・判じ絵" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-107"><strong>107</strong> · 文に混ざる淡い色面・言葉を絵に置き換え・判じ絵</a><br><sub>写真の花や窓、道と、そこに感じる風を小さな絵にして、文中の言葉と入れ替え、読める短い詩にまとめます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-108"><img src="./assets/roster/108.jpg" alt="XXD Panel 108 · 手切り紙片・シルクスクリーンの重ね刷り・現代風の年画" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-108"><strong>108</strong> · 手切り紙片・シルクスクリーンの重ね刷り・現代風の年画</a><br><sub>写真のいちばん見分けやすい形を切り出し、静かで民芸の趣がある色紙を使ったコラージュに仕立てます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-109"><img src="./assets/roster/109.jpg" alt="XXD Panel 109 · 柔らかな色の大ブロック・幾何学コラージュ・上製ノート" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-109"><strong>109</strong> · 柔らかな色の大ブロック・幾何学コラージュ・上製ノート</a><br><sub>写真をいくつかの大きな四角に分け、柔らかな色で組み直して、何を描いたのか伝わる姿にします。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-110"><img src="./assets/roster/110.jpg" alt="XXD Panel 110 · 実景の切り抜き・アクリルの縁取り・旅のルートマップ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-110"><strong>110</strong> · 実景の切り抜き・アクリルの縁取り・旅のルートマップ</a><br><sub>写真の中の覚えておきたい小物を、ルートと余白のある暮らしの地図にまとめます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-111"><img src="./assets/roster/111.jpg" alt="XXD Panel 111 · 毛羽立つ綿麻布・太糸の並縫い・布の小さな壁掛け" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-111"><strong>111</strong> · 毛羽立つ綿麻布・太糸の並縫い・布の小さな壁掛け</a><br><sub>写真の中で心に残るつながりを、ぬくもりのある布のコラージュに縫い留めます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-112"><img src="./assets/roster/112.jpg" alt="XXD Panel 112 · 毛羽立つ横帯・クレヨンの手描き・手漉き紙のカード" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-112"><strong>112</strong> · 毛羽立つ横帯・クレヨンの手描き・手漉き紙のカード</a><br><sub>毛羽立った不揃いの色紙の帯が、金色をほのかに添えた小さく静かな記憶を受け止めます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-113"><img src="./assets/roster/113.jpg" alt="XXD Panel 113 · 貝殻片・ピクセル格子のコラージュ・展示用サンプルボード" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-113"><strong>113</strong> · 貝殻片・ピクセル格子のコラージュ・展示用サンプルボード</a><br><sub>200枚に満たない貝殻の四角いかけらで写真のモチーフを組み立て、縁から少しずつ余白へ散らしていきます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-114"><img src="./assets/roster/114.jpg" alt="XXD Panel 114 · クレヨンのかすれ・手ちぎりコラージュ・旅の切り抜き帳" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-114"><strong>114</strong> · クレヨンのかすれ・手ちぎりコラージュ・旅の切り抜き帳</a><br><sub>写真を、紙の風合いが息づくパステルの手帳落書きコラージュに描き直します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-115"><img src="./assets/roster/115.jpg" alt="XXD Panel 115 · ちぎり紙の短冊・パステルの手描き・手作りのギフトカード" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-115"><strong>115</strong> · ちぎり紙の短冊・パステルの手描き・手作りのギフトカード</a><br><sub>写真の大切な記憶を、レトロな紙に小さなパステルの落書きスタンプとして描きます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-116"><img src="./assets/roster/116.jpg" alt="XXD Panel 116 · パステルの落書き・タイプライターの文字組み・花束のメモ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-116"><strong>116</strong> · パステルの落書き・タイプライターの文字組み・花束のメモ</a><br><sub>ごく淡い紙に、写真のはっきりした輪郭を、粒子感のある太い色付きクレヨンの線で描きます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-117"><img src="./assets/roster/117.jpg" alt="XXD Panel 117 · 斜め文字と細線・淡いパステルのコラージュ・書店の紙袋" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-117"><strong>117</strong> · 斜め文字と細線・淡いパステルのコラージュ・書店の紙袋</a><br><sub>写真から視線のよりどころをひとつ拾い、細い線と淡彩で余白の多い1枚に組み直します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-118"><img src="./assets/roster/118.jpg" alt="XXD Panel 118 · 鉛筆の灰色にひとさじの色・非対称構図・書店の包装紙" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-118"><strong>118</strong> · 鉛筆の灰色にひとさじの色・非対称構図・書店の包装紙</a><br><sub>写真の中に残したい関係を、鉛筆と大きな余白で組み直します。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-119"><img src="./assets/roster/119.jpg" alt="XXD Panel 119 · 布片の静物・手縫いのステッチ・麻布の巾着" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-119"><strong>119</strong> · 布片の静物・手縫いのステッチ・麻布の巾着</a><br><sub>少ない布片と針目で、写真に残るいちばん温かな記憶を伝えます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-120"><img src="./assets/roster/120.jpg" alt="XXD Panel 120 · はみ出す補助線・建築透視の手描き・設計スケッチブック" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-120"><strong>120</strong> · はみ出す補助線・建築透視の手描き・設計スケッチブック</a><br><sub>写真に写る空間の記憶を、余白をたっぷり取った建築コンセプトスケッチに描き起こします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-121"><img src="./assets/roster/121.jpg" alt="XXD Panel 121 · 太いクレヨンの彩色・文字と絵をずらす・2つ折りカード" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-121"><strong>121</strong> · 太いクレヨンの彩色・文字と絵をずらす・2つ折りカード</a><br><sub>日常の写真にあるちょっとした気分を、余白たっぷりの、言葉の気が利いたイラストにします。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-122"><img src="./assets/roster/122.jpg" alt="XXD Panel 122 · 赤い斜めの手書き・単色ハーフトーン・コピー刷りの公演案内" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-122"><strong>122</strong> · 赤い斜めの手書き・単色ハーフトーン・コピー刷りの公演案内</a><br><sub>写真の主役を黒とグレーの網点で刷った小さな絵にし、横に赤い手書き文字を1行だけ添えます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-123"><img src="./assets/roster/123.jpg" alt="XXD Panel 123 · 赤青の走る線・色鉛筆のクロスハッチング・綿紙の詩箋" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-123"><strong>123</strong> · 赤青の走る線・色鉛筆のクロスハッチング・綿紙の詩箋</a><br><sub>赤と青の2本の色鉛筆と角張った線で、写真の主役を小さく力強い手描きの絵に描き直します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-124"><img src="./assets/roster/124.jpg" alt="XXD Panel 124 · 毛羽立つ麻布・アップリケ・絵本の一場面" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-124"><strong>124</strong> · 毛羽立つ麻布・アップリケ・絵本の一場面</a><br><sub>写真の主役を、大きな布片と少しの縫い目で、温かみのあるアップリケの絵に仕立てます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-125"><img src="./assets/roster/125.jpg" alt="XXD Panel 125 · 歪んだ手書き・オイルパステルのかすれ塗り・卓上カレンダー" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-125"><strong>125</strong> · 歪んだ手書き・オイルパステルのかすれ塗り・卓上カレンダー</a><br><sub>クレヨンとオイルパステルで写真の主役を素朴に描き、明るい差し色が映える絵本の小さな挿絵にします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-126"><img src="./assets/roster/126.jpg" alt="XXD Panel 126 · ちぎり紙を重ねた小物・非対称構図・枕元のメモ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-126"><strong>126</strong> · ちぎり紙を重ねた小物・非対称構図・枕元のメモ</a><br><sub>写真を切手ほどの大きさの水彩とちぎり紙のコラージュに縮め、広い手漉き紙の余白に置きます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-127"><img src="./assets/roster/127.jpg" alt="XXD Panel 127 · ちぎり写真・ミクストメディアのコラージュ・額装の絵" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-127"><strong>127</strong> · ちぎり写真・ミクストメディアのコラージュ・額装の絵</a><br><sub>写真を建築家の研究ノートのような小さなコラージュに仕立て、数本の構造線と手書きのメモを添えます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-128"><img src="./assets/roster/128.jpg" alt="XXD Panel 128 · 金縁の円章・有線七宝・襟元の小さなピン" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-128"><strong>128</strong> · 金縁の円章・有線七宝・襟元の小さなピン</a><br><sub>写真を円形のエナメルバッジに収め、上品なセリフ体の文字を数行添えた、ミニマルな旅のポスターのような仕上がりです。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-129"><img src="./assets/roster/129.jpg" alt="XXD Panel 129 · にじむ大円・色の拡散・書斎の小さな色紙" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-129"><strong>129</strong> · にじむ大円・色の拡散・書斎の小さな色紙</a><br><sub>写真の主役を東洋風のシルエットにまとめ、縁がやわらかく光る大きな単色の幾何形を添えます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-130"><img src="./assets/roster/130.jpg" alt="XXD Panel 130 · 黒灰の網点・多角形の切り面・ギャラリーのシルク版画" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-130"><strong>130</strong> · 黒灰の網点・多角形の切り面・ギャラリーのシルク版画</a><br><sub>写真の主役を黒・白・灰のハードエッジな幾何学的な面に切り分け、強い差し色を1〜2か所加えます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-131"><img src="./assets/roster/131.jpg" alt="XXD Panel 131 · 粗い黒の縁取り・実写の切り抜き・寮のコルクボード" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-131"><strong>131</strong> · 粗い黒の縁取り・実写の切り抜き・寮のコルクボード</a><br><sub>写真を小さなひとかたまりに切り抜いて白い紙に貼り、太い黒枠といくつかの落書きを描き足します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-132"><img src="./assets/roster/132.jpg" alt="XXD Panel 132 · 半分余白の小景・ペンと淡彩・旅の宿のおやすみカード" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-132"><strong>132</strong> · 半分余白の小景・ペンと淡彩・旅の宿のおやすみカード</a><br><sub>手描きの揺れるペン線と暖色の淡彩を少し添えて、写真を切手大の街角スケッチにします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-133"><img src="./assets/roster/133.jpg" alt="XXD Panel 133 · 重なる淡彩の円・点刻版画・香水のムエット" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-133"><strong>133</strong> · 重なる淡彩の円・点刻版画・香水のムエット</a><br><sub>写真の主役に同じ色の半透明な形を何層も重ね刷りし、重なるほど色を濃くして、細かな点刻で立体感を描き出します。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-134"><img src="./assets/roster/134.jpg" alt="XXD Panel 134 · 下辺の幅広い色帯・パステルのかすれ塗り・お祝いカード" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-134"><strong>134</strong> · 下辺の幅広い色帯・パステルのかすれ塗り・お祝いカード</a><br><sub>上部には大きな余白、中央には小さな物語の主役、下部には色が混ざり合う幅広い色帯。絵本の1ページのようです。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-135"><img src="./assets/roster/135.jpg" alt="XXD Panel 135 · 傾いたかすれ文字・色数を絞った特色・地下ライブのポスター" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-135"><strong>135</strong> · 傾いたかすれ文字・色数を絞った特色・地下ライブのポスター</a><br><sub>粗い手描きの線と、ぶつかり合う数色の特色、印刷の粒子感で、写真をストリートジンのポスターに仕上げます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-136"><img src="./assets/roster/136.jpg" alt="XXD Panel 136 · 点々と暖色の小物・キャンバスアクリル画・枕元の小さな絵" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-136"><strong>136</strong> · 点々と暖色の小物・キャンバスアクリル画・枕元の小さな絵</a><br><sub>写真を素朴で詩的なシュルレアリスムの小さなキャンバス画に描き換え、でたらめなのに妙にしっくりくる関係をひとつ残します。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-137"><img src="./assets/roster/137.jpg" alt="XXD Panel 137 · ローラーのかすれた円・エッチング線画・画廊のカレンダー" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-137"><strong>137</strong> · ローラーのかすれた円・エッチング線画・画廊のカレンダー</a><br><sub>細いエッチングの線でごく小さな主役を描き、かすれた印刷の色面を1、2枚重ねます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-138"><img src="./assets/roster/138.jpg" alt="XXD Panel 138 · 白い紙に差し色ひとつ・紙のレリーフ・餅茶の包み紙" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-138"><strong>138</strong> · 白い紙に差し色ひとつ・紙のレリーフ・餅茶の包み紙</a><br><sub>手漉きのコットン紙の折り目やエンボス、切り重ねで、写真を白い紙の上の小さな浅浮き彫りにします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-139"><img src="./assets/roster/139.jpg" alt="XXD Panel 139 · 極細の縦横線・プロッタードローイング・方眼紙" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-139"><strong>139</strong> · 極細の縦横線・プロッタードローイング・方眼紙</a><br><sub>写真を極細の縦横線が広がる小さな場に置き換えます。遠くからは抽象的な構造に見え、近づくと元のモチーフがうっすら見えてきます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-140"><img src="./assets/roster/140.jpg" alt="XXD Panel 140 · 毛羽立つ小島・オイルパステルのかすれ塗り・菓子箱の敷き紙" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-140"><strong>140</strong> · 毛羽立つ小島・オイルパステルのかすれ塗り・菓子箱の敷き紙</a><br><sub>写真を白い紙の中央に小さなガッシュとオイルパステルの絵としてまとめ、大切にしまっておきたい記憶のように仕上げます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-141"><img src="./assets/roster/141.jpg" alt="XXD Panel 141 · 揺れる黒い細線・部分的な淡彩・素白の封筒" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-141"><strong>141</strong> · 揺れる黒い細線・部分的な淡彩・素白の封筒</a><br><sub>写真の主役を、細く少し揺れる手描きの線で数本だけ描き、周りにはほとんど余白を残します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-142"><img src="./assets/roster/142.jpg" alt="XXD Panel 142 · はみ出す大きな文字・文字マスク・展示館の大きな垂れ幕" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-142"><strong>142</strong> · はみ出す大きな文字・文字マスク・展示館の大きな垂れ幕</a><br><sub>写真から一語を選び、引き伸ばした字形にモチーフをはめ込み、文字と画像を一体に見せます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-143"><img src="./assets/roster/143.jpg" alt="XXD Panel 143 · 色文字の輪郭・タイポイラスト・ガラス額装アート" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-143"><strong>143</strong> · 色文字の輪郭・タイポイラスト・ガラス額装アート</a><br><sub>写真から抽出した言葉で被写体の輪郭と明暗を描き、遠くから見ると絵、近づくとすべて文字です。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-144"><img src="./assets/roster/144.jpg" alt="XXD Panel 144 · 大きな単色円・白抜きの図柄・コーヒーカップのコースター" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-144"><strong>144</strong> · 大きな単色円・白抜きの図柄・コーヒーカップのコースター</a><br><sub>写真の主役を細い線描とひとつの幾何学的な色面で描き直します。色面の中では白抜きにし、枠を越えた部分は線描に戻します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-145"><img src="./assets/roster/145.jpg" alt="XXD Panel 145 · かすれた大セリフ体・彫版のハッチング・レトロな酒ラベル" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-145"><strong>145</strong> · かすれた大セリフ体・彫版のハッチング・レトロな酒ラベル</a><br><sub>彫刻のようなハッチングや点描、網点を使い、写真を数色の特色で重ね刷りしたレトロな小景に仕上げます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-146"><img src="./assets/roster/146.jpg" alt="XXD Panel 146 · 細密刻線・色数を絞った平塗り・スカーフ案" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-146"><strong>146</strong> · 細密刻線・色数を絞った平塗り・スカーフ案</a><br><sub>細かな刻線と数色の明るい平塗りで、写真の主役をスカーフ柄のような博物学の小さなモチーフに描きます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-147"><img src="./assets/roster/147.jpg" alt="XXD Panel 147 · 海苔ご飯の絵・食材への置き換え・コンビニ弁当" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-147"><strong>147</strong> · 海苔ご飯の絵・食材への置き換え・コンビニ弁当</a><br><sub>写真の中のものをすべて食材に置き換え、透明なコンビニ弁当の容器に詰めて、真上から撮った商品写真にします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-148"><img src="./assets/roster/148.jpg" alt="XXD Panel 148 · 破れ写真片・ミクストメディアコラージュ・旅のスクラップ帳" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-148"><strong>148</strong> · 破れ写真片・ミクストメディアコラージュ・旅のスクラップ帳</a><br><sub>写真のかけらや付箋、テープ、チケット、手書き文字を組み合わせて、余白たっぷりの自分だけの日記ページに仕立てます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-149"><img src="./assets/roster/149.jpg" alt="XXD Panel 149 · ちぎり紙の色面・クレヨン質感の平塗り・絵入りスマホケース" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-149"><strong>149</strong> · ちぎり紙の色面・クレヨン質感の平塗り・絵入りスマホケース</a><br><sub>紙のざらつきやクレヨンの粒を感じる大きな色面で、写真の主役を切り紙コラージュのように組み直します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-150"><img src="./assets/roster/150.jpg" alt="XXD Panel 150 · 粗い無地の色面・レトロな切り紙・上製エッセイ集" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-150"><strong>150</strong> · 粗い無地の色面・レトロな切り紙・上製エッセイ集</a><br><sub>数枚の色紙を切り抜いたシルエットや幾何学的・有機的な形で、写真をミッドセンチュリーモダン風の小さな切り紙コラージュに仕立てます。</sub></td>
  </tr>
</table>

</details>

<details>
<summary><strong>151–200</strong></summary>

<table>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-151"><img src="./assets/roster/151.jpg" alt="XXD Panel 151 · 明るい柔らか色面・素朴な平面手描き・持ち帰りホットカップ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-151"><strong>151</strong> · 明るい柔らか色面・素朴な平面手描き・持ち帰りホットカップ</a><br><sub>平塗りの色面とゆらぐ手描きの線で、写真の中からいちばん個性のある部分だけを描きます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-152"><img src="./assets/roster/152.jpg" alt="XXD Panel 152 · 単色の幅広い帯・切り紙コラージュ・紙のミニチュア劇場" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-152"><strong>152</strong> · 単色の幅広い帯・切り紙コラージュ・紙のミニチュア劇場</a><br><sub>写真の主役をいくつかの紙片に切り抜き、画面の下を横切る単色の帯に貼り合わせます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-153"><img src="./assets/roster/153.jpg" alt="XXD Panel 153 · 緑ペンの星と短句・単色の線画・方眼ノート" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-153"><strong>153</strong> · 緑ペンの星と短句・単色の線画・方眼ノート</a><br><sub>写真の主役を、緑の水性ペン1本で方眼紙にさらっと描いたような絵にします。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-154"><img src="./assets/roster/154.jpg" alt="XXD Panel 154 · ドットの小景色・色数を絞ったドット絵・ゲームのエンド画面" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-154"><strong>154</strong> · ドットの小景色・色数を絞ったドット絵・ゲームのエンド画面</a><br><sub>写真の主役を小さな16ビット風のドット絵にして、広い余白を残します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-155"><img src="./assets/roster/155.jpg" alt="XXD Panel 155 · 浮かぶ街角・ペンと淡彩・建築提案図" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-155"><strong>155</strong> · 浮かぶ街角・ペンと淡彩・建築提案図</a><br><sub>写真を一点透視のペン線画に描き起こし、ごく淡い水彩をそっと重ねます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-156"><img src="./assets/roster/156.jpg" alt="XXD Panel 156 · 太い2色インク面・版ズレの重ね刷り・詩集の裏表紙" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-156"><strong>156</strong> · 太い2色インク面・版ズレの重ね刷り・詩集の裏表紙</a><br><sub>写真の主役を2色のインクだけで、少し版ズレのあるリソグラフ風の小さなイラストにします。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-157"><img src="./assets/roster/157.jpg" alt="XXD Panel 157 · かすれた墨跡・金石拓本・碑拓の1枚もの" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-157"><strong>157</strong> · かすれた墨跡・金石拓本・碑拓の1枚もの</a><br><sub>写真の主役を古代の石刻拓本に仕立て、墨のかすれや欠けを残しながら、広い紙面に静かに映し出します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-158"><img src="./assets/roster/158.jpg" alt="XXD Panel 158 · 鉛筆の描きかけ・ミクストメディアコラージュ・画室の下絵袋" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-158"><strong>158</strong> · 鉛筆の描きかけ・ミクストメディアコラージュ・画室の下絵袋</a><br><sub>ちぎった本のページや新聞の切れ端、ゆるい鉛筆線で、写真の主役を小さな紙の作品に仕立てます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-159"><img src="./assets/roster/159.jpg" alt="XXD Panel 159 · 文字とドットの影絵・ビットマップ化・昔のファクス用紙" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-159"><strong>159</strong> · 文字とドットの影絵・ビットマップ化・昔のファクス用紙</a><br><sub>文字やドットマトリクス、網点を使って写真の主役を描き直し、画像と一体になったビットマップのタイトルを添えます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-160"><img src="./assets/roster/160.jpg" alt="XXD Panel 160 · 途切れる細い墨線・透明水彩・旅のスケッチブック" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-160"><strong>160</strong> · 途切れる細い墨線・透明水彩・旅のスケッチブック</a><br><sub>写真の主役を、ラフな墨のスケッチ線と透明水彩を数筆使って、小さなペンと淡彩のスケッチに仕上げます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-161"><img src="./assets/roster/161.jpg" alt="XXD Panel 161 · かすれた水彩の色面・枠からはみ出す構図・画室のカラー習作" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-161"><strong>161</strong> · かすれた水彩の色面・枠からはみ出す構図・画室のカラー習作</a><br><sub>白い紙の中央に手塗りの色面を小さなキャンバスのように置き、主役を中に描きながら少しだけ外へはみ出させます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-162"><img src="./assets/roster/162.jpg" alt="XXD Panel 162 · 幅広の白縁・オイルパステルのベタ塗り・手作りの紙人形" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-162"><strong>162</strong> · 幅広の白縁・オイルパステルのベタ塗り・手作りの紙人形</a><br><sub>写真の主役を、クレヨンのざらついた質感を生かした童話絵本風の小さな絵に描き、手で切った白い紙を後ろに添えます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-163"><img src="./assets/roster/163.jpg" alt="XXD Panel 163 · 小さなシルエット・平らな色面で簡略化・コットンの防塵袋" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-163"><strong>163</strong> · 小さなシルエット・平らな色面で簡略化・コットンの防塵袋</a><br><sub>写真の主役を、すっきりした単色の色面で小さなスタンプのようにまとめ、画面のど真ん中に置きます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-164"><img src="./assets/roster/164.jpg" alt="XXD Panel 164 · 淡墨に浮かぶ山・建築製図の線描・庭園絵巻" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-164"><strong>164</strong> · 淡墨に浮かぶ山・建築製図の線描・庭園絵巻</a><br><sub>写真を淡墨の山水に浮かぶ小さな建築風景に仕立て、建築家のスケッチのような線描に橙をひとさじ添えます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-165"><img src="./assets/roster/165.jpg" alt="XXD Panel 165 · 中央の縦の裂け目・幾何学色面のコラージュ・窓あき紙工芸箱" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-165"><strong>165</strong> · 中央の縦の裂け目・幾何学色面のコラージュ・窓あき紙工芸箱</a><br><sub>淡い色の紙の中央に縦の裂け目を入れ、写真の主役を幾何学的な色のかたまりで裂け目からのぞかせます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-166"><img src="./assets/roster/166.jpg" alt="XXD Panel 166 · ミルク色の面取り四角台・アイソメトリック視点・建築模型" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-166"><strong>166</strong> · ミルク色の面取り四角台・アイソメトリック視点・建築模型</a><br><sub>写真の主役をアイソメトリックなミニチュア模型に仕立て、層を重ねて浮き上がらせます。低いレリーフのようです。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-167"><img src="./assets/roster/167.jpg" alt="XXD Panel 167 · 彩色インクの巻き波・厚いインクのレリーフ・手作りカード" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-167"><strong>167</strong> · 彩色インクの巻き波・厚いインクのレリーフ・手作りカード</a><br><sub>写真の主役を中央の抽象的な波形に配し、厚く盛ったインクで押し出したレリーフのように見せます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-168"><img src="./assets/roster/168.jpg" alt="XXD Panel 168 · 毛羽立つ色の四角・白抜き・水彩カード" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-168"><strong>168</strong> · 毛羽立つ色の四角・白抜き・水彩カード</a><br><sub>白い紙に暖色の色面を何層も刷り重ね、あえて残した紙の白を画面の主役にします。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-169"><img src="./assets/roster/169.jpg" alt="XXD Panel 169 · 炭の線の小景・淡彩の部分着彩・章末の小さな飾り" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-169"><strong>169</strong> · 炭の線の小景・淡彩の部分着彩・章末の小さな飾り</a><br><sub>炭黒のゆるやかな墨線と数筆の黄土色の淡彩で、写真の主役を小さな独立した挿絵に描き、要所まで描いたら筆を止めます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-170"><img src="./assets/roster/170.jpg" alt="XXD Panel 170 · 炭黒と錆色の孤影・オイルパステルのかすれ・雑誌のカット" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-170"><strong>170</strong> · 炭黒と錆色の孤影・オイルパステルのかすれ・雑誌のカット</a><br><sub>炭黒と錆色の赤だけを使い、ざらついたクレヨンの数筆で、写真の主役を小さな挿絵に描きます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-171"><img src="./assets/roster/171.jpg" alt="XXD Panel 171 · 細い灰色の縦線・小島の点在構図・茶室の掛け軸" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-171"><strong>171</strong> · 細い灰色の縦線・小島の点在構図・茶室の掛け軸</a><br><sub>広い生成り色の余白に淡い縦線を数本すっと立て、写真の人や物を小さな島のように点在させます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-172"><img src="./assets/roster/172.jpg" alt="XXD Panel 172 · 淡彩の大きな円・半透明の重なり・ギャラリーの招待状" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-172"><strong>172</strong> · 淡彩の大きな円・半透明の重なり・ギャラリーの招待状</a><br><sub>写真の主役を中央に小さく置き、その後ろに淡い半透明の幾何学模様をいくつか浮かべます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-173"><img src="./assets/roster/173.jpg" alt="XXD Panel 173 · 温かな白の小さな紙景・余白構図・駅ホームの公共広告" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-173"><strong>173</strong> · 温かな白の小さな紙景・余白構図・駅ホームの公共広告</a><br><sub>写真を、古い本のページと文字でできた小さな紙の風景にぎゅっと縮め、広い温かみのある白の中に浮かべます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-174"><img src="./assets/roster/174.jpg" alt="XXD Panel 174 · 白ふち絵片・太線パステルコラージュ・旅の記念アルバム" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-174"><strong>174</strong> · 白ふち絵片・太線パステルコラージュ・旅の記念アルバム</a><br><sub>写真の主役を太いタッチで手描きしたステッカーに分け、画面の中心に集めてひとつの姿にします。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-175"><img src="./assets/roster/175.jpg" alt="XXD Panel 175 · 琥珀色の小景・多層の浅い紙レリーフ・紙の壁飾り" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-175"><strong>175</strong> · 琥珀色の小景・多層の浅い紙レリーフ・紙の壁飾り</a><br><sub>写真を小さな多層の象牙色の紙レリーフに仕立て、紙の層のあいだから暖かな琥珀色の光が差します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-176"><img src="./assets/roster/176.jpg" alt="XXD Panel 176 · 細い金線の環・細密な線描・彩色の懐中時計の文字盤" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-176"><strong>176</strong> · 細い金線の環・細密な線描・彩色の懐中時計の文字盤</a><br><sub>写真の主役を、細密な線で描いた精巧な円盤の中心に据えます。層を重ねて浮かせ、外へ向かうほど間隔を広げます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-177"><img src="./assets/roster/177.jpg" alt="XXD Panel 177 · 青緑の花枝の丸い風景・多色刷り版画・旅のしおり" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-177"><strong>177</strong> · 青緑の花枝の丸い風景・多色刷り版画・旅のしおり</a><br><sub>写真の魅力を小さな不定形の版画風の島にぎゅっと収め、濃紺、灰みのあるオリーブグリーン、少しの橙赤色で描き出します。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-178"><img src="./assets/roster/178.jpg" alt="XXD Panel 178 · 苔色の小さな印・素朴な線描・走り書きのメモ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-178"><strong>178</strong> · 苔色の小さな印・素朴な線描・走り書きのメモ</a><br><sub>写真を、古いインクでさっと描いた小さな印にまとめます。古い手帳の隅に描いたひと筆のようです。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-179"><img src="./assets/roster/179.jpg" alt="XXD Panel 179 · 波打つ紙帯・ミニチュアコラージュ・詩集の小冊子" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-179"><strong>179</strong> · 波打つ紙帯・ミニチュアコラージュ・詩集の小冊子</a><br><sub>写真の中の印象的なものをいくつかミニチュアの展示品に変え、宙に浮かぶ象牙色の紙帯の上に間をあけて並べます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-180"><img src="./assets/roster/180.jpg" alt="XXD Panel 180 · 褪せた二重円・木版スタンプの重ね押し・旅の記念スタンプ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-180"><strong>180</strong> · 褪せた二重円・木版スタンプの重ね押し・旅の記念スタンプ</a><br><sub>写真の主役と周りの手がかりを1つか2つ、古びた象牙色の紙に押した丸いレトロな記念スタンプに彫ります。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-181"><img src="./assets/roster/181.jpg" alt="XXD Panel 181 · 墨線に朱印・彩墨の写意・素紙の折り扇" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-181"><strong>181</strong> · 墨線に朱印・彩墨の写意・素紙の折り扇</a><br><sub>墨を主役に淡彩を添え、写真を余白たっぷりの小さな文人画に仕立てます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-182"><img src="./assets/roster/182.jpg" alt="XXD Panel 182 · 四角いピクセル画・アンチエイリアスなし・白ふちのスライド" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-182"><strong>182</strong> · 四角いピクセル画・アンチエイリアスなし・白ふちのスライド</a><br><sub>写真の主役を輪郭の硬い小さな四角いピクセル画にまとめ、広い余白にそっと置きます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-183"><img src="./assets/roster/183.jpg" alt="XXD Panel 183 · 松葉色の小景・隅寄せ構図・ホテルのカードキーケース" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-183"><strong>183</strong> · 松葉色の小景・隅寄せ構図・ホテルのカードキーケース</a><br><sub>写真の主役を、隅に寄せた小さな自然の形のまとまりに。クリーム色の地を深緑で引き締めます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-184"><img src="./assets/roster/184.jpg" alt="XXD Panel 184 · 木の窓辺の静物・墨線と淡彩・旅の蔵書票" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-184"><strong>184</strong> · 木の窓辺の静物・墨線と淡彩・旅の蔵書票</a><br><sub>写真に写った暮らしの細部を小さな正方形の情景に詰め込み、ゆるやかな線画と色鉛筆、水彩で描きます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-185"><img src="./assets/roster/185.jpg" alt="XXD Panel 185 · 淡いアイスブルー・余白を活かした構図・散文の単行本" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-185"><strong>185</strong> · 淡いアイスブルー・余白を活かした構図・散文の単行本</a><br><sub>写真の主役を小さな白黒の手描きステッカー風グラフィックにし、淡い色を1か所だけ添えます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-186"><img src="./assets/roster/186.jpg" alt="XXD Panel 186 · 9つの断片・フラットカラーの描き直し・展示空間の連作" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-186"><strong>186</strong> · 9つの断片・フラットカラーの描き直し・展示空間の連作</a><br><sub>写真を記憶に残る9つの断片に分け、柔らかなフラットカラーの幾何学的な色面で9マスに並べます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-187"><img src="./assets/roster/187.jpg" alt="XXD Panel 187 · 古紙と極太文字・写真断片コラージュ・アーカイブ資料袋" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-187"><strong>187</strong> · 古紙と極太文字・写真断片コラージュ・アーカイブ資料袋</a><br><sub>写真の主役を、写真の断片と製図線を重ねたアーカイブ風コラージュに仕立て、背後に特大の文字を敷きます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-188"><img src="./assets/roster/188.jpg" alt="XXD Panel 188 · 淡い砂金色の大見出し・小さな主役の構図・博物館の入場券" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-188"><strong>188</strong> · 淡い砂金色の大見出し・小さな主役の構図・博物館の入場券</a><br><sub>写真の主役を小さな建築標本に縮め、古紙色の余白に置き、砂金色の見出しを添えます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-189"><img src="./assets/roster/189.jpg" alt="XXD Panel 189 · 二重枠の細いサイド欄・特色の重ね刷り・古い缶のラベル" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-189"><strong>189</strong> · 二重枠の細いサイド欄・特色の重ね刷り・古い缶のラベル</a><br><sub>写真を古いマッチ箱ラベルの小さな挿絵にし、二重の枠と細いサイド欄を添えます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-190"><img src="./assets/roster/190.jpg" alt="XXD Panel 190 · 縁がほどける淡彩画・パステルのかすれ塗り・アトリエ習作" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-190"><strong>190</strong> · 縁がほどける淡彩画・パステルのかすれ塗り・アトリエ習作</a><br><sub>写真を、小さく素朴なパステル画に描きます。冷たいグレーを基調に、暖色をほんの少し添えます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-191"><img src="./assets/roster/191.jpg" alt="XXD Panel 191 · 毛羽立つ四角絵・パステルのかすれ塗り・海辺のおみやげ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-191"><strong>191</strong> · 毛羽立つ四角絵・パステルのかすれ塗り・海辺のおみやげ</a><br><sub>写真を、縁が毛羽立った小さな長方形のパステル色面に描き、広い余白に浮かべます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-192"><img src="./assets/roster/192.jpg" alt="XXD Panel 192 · クラフト紙の人影・2色シルクスクリーン・フォークの歌詞帳" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-192"><strong>192</strong> · クラフト紙の人影・2色シルクスクリーン・フォークの歌詞帳</a><br><sub>写真を小さなシルエット図形にまとめ、レトロな色合いの2〜4色で紙に刷ります。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-193"><img src="./assets/roster/193.jpg" alt="XXD Panel 193 · 灰青の横帯風景・水彩のかすれ塗り・映画祭冊子" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-193"><strong>193</strong> · 灰青の横帯風景・水彩のかすれ塗り・映画祭冊子</a><br><sub>写真を、淡い色の低い台座に載った、灰色を基調とする小さな水彩画に描き起こし、周りに紙の余白を広く残します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-194"><img src="./assets/roster/194.jpg" alt="XXD Panel 194 · 四角い厚切り台・アイソメトリック・ミニチュアオルゴール" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-194"><strong>194</strong> · 四角い厚切り台・アイソメトリック・ミニチュアオルゴール</a><br><sub>写真の主役を、平らな台座から立ち上がるアイソメトリックな立体模型に仕立てます。色使いは明るく。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-195"><img src="./assets/roster/195.jpg" alt="XXD Panel 195 · 風景を宿す人影・部分着彩・個人の写真アルバム" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-195"><strong>195</strong> · 風景を宿す人影・部分着彩・個人の写真アルバム</a><br><sub>写真を白黒と暖かみのあるグレーのアーカイブ風フォトモンタージュに組み直し、元の写真から明るい色を差し色としてひとつだけ残します。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-196"><img src="./assets/roster/196.jpg" alt="XXD Panel 196 · 淡い影を引く人・鳥瞰視点・レコードジャケット" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-196"><strong>196</strong> · 淡い影を引く人・鳥瞰視点・レコードジャケット</a><br><sub>写真の人物を真俯瞰で捉え、円とカプセル形の平らな幾何学模様で描き直します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-197"><img src="./assets/roster/197.jpg" alt="XXD Panel 197 · 丸い彩色鳥かご・民芸調フラット手描き・卓上スノードーム" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-197"><strong>197</strong> · 丸い彩色鳥かご・民芸調フラット手描き・卓上スノードーム</a><br><sub>写真のテーマを鳥かごに収め、平面的で温かな民芸調の手描きで小さな世界に描きます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-198"><img src="./assets/roster/198.jpg" alt="XXD Panel 198 · 雲に浮く小物・ハーフトーンドット・童話劇の幕" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-198"><strong>198</strong> · 雲に浮く小物・ハーフトーンドット・童話劇の幕</a><br><sub>写真の主役を、重力から解き放たれたコンセプチュアルなファッションイラストに描き、コラージュやハーフトーンドット、色数を絞った印刷で仕上げます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-199"><img src="./assets/roster/199.jpg" alt="XXD Panel 199 · 明るい色面・ハーフトーンドット・クラフト市ポスター" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-199"><strong>199</strong> · 明るい色面・ハーフトーンドット・クラフト市ポスター</a><br><sub>写真の主役を数枚の小さなファッションイラストに縮め、明るい暖かみのある白の大きな余白に浮かべます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-200"><img src="./assets/roster/200.jpg" alt="XXD Panel 200 · 霧がかった青の細線画・余白構図・手書きメモ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-200"><strong>200</strong> · 霧がかった青の細線画・余白構図・手書きメモ</a><br><sub>霧がかった青灰色1色のゆったりした線で、写真をスケッチの跡が残る小さな線画に仕上げます。</sub></td>
  </tr>
</table>

</details>

<details>
<summary><strong>201–250</strong></summary>

<table>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-201"><img src="./assets/roster/201.jpg" alt="XXD Panel 201 · 陶土の台座・手作りミニチュア情景・机上の置物" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-201"><strong>201</strong> · 陶土の台座・手作りミニチュア情景・机上の置物</a><br><sub>写真の主役をクリーム系の手作りミニチュアに仕立て、広い余白の中にそっと置きます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-202"><img src="./assets/roster/202.jpg" alt="XXD Panel 202 · 水彩のひと筆・補助線構図・キャンプへの招待状" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-202"><strong>202</strong> · 水彩のひと筆・補助線構図・キャンプへの招待状</a><br><sub>写真から構造の軸をいくつか拾い、主役をその線に掛けるように青みがかった灰色の幾何学的な線画にします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-203"><img src="./assets/roster/203.jpg" alt="XXD Panel 203 · 毛羽立つ絵の具・パレットナイフの厚塗り・スケッチ板" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-203"><strong>203</strong> · 毛羽立つ絵の具・パレットナイフの厚塗り・スケッチ板</a><br><sub>写真を厚塗りの油彩画の小景に描き、広い余白に配して、アートポストカードのように仕上げます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-204"><img src="./assets/roster/204.jpg" alt="XXD Panel 204 · 霧の残像・にじむ柔らかな光・マットなトレーシングペーパー" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-204"><strong>204</strong> · 霧の残像・にじむ柔らかな光・マットなトレーシングペーパー</a><br><sub>写真の主役を、柔らかな光とぼやけたシルエットがにじむ小さなひとまとまりに変え、光が残した記憶のように描きます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-205"><img src="./assets/roster/205.jpg" alt="XXD Panel 205 · 雲形写真・手描き線画の重ね描き・暮らしの季刊誌" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-205"><strong>205</strong> · 雲形写真・手描き線画の重ね描き・暮らしの季刊誌</a><br><sub>写真を丸みのある有機的な形に切り抜き、細い手描き線画を重ねます。暖かみのある色調に、テラコッタオレンジを少し添えます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-206"><img src="./assets/roster/206.jpg" alt="XXD Panel 206 · 水色の切り紙風景・厚紙レリーフ・旅アルバムの表紙" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-206"><strong>206</strong> · 水色の切り紙風景・厚紙レリーフ・旅アルバムの表紙</a><br><sub>写真の主役を、紙片を幾重にも重ねた浅いレリーフの小景に仕立てます。柔らかな紙の色と広い余白を使います。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-207"><img src="./assets/roster/207.jpg" alt="XXD Panel 207 · 青いちぎり縁写真・ミクストメディアコラージュ・紙アルバム" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-207"><strong>207</strong> · 青いちぎり縁写真・ミクストメディアコラージュ・紙アルバム</a><br><sub>写真を中央に小さく置き、写真と線画を組み合わせたコラージュに仕立てます。淡い青と白を背景にした、雑誌の挿し込みページのようです。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-208"><img src="./assets/roster/208.jpg" alt="XXD Panel 208 · 青とピンクの色面・図地反転・絵画展の招待状" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-208"><strong>208</strong> · 青とピンクの色面・図地反転・絵画展の招待状</a><br><sub>写真を、青とピンクの色面と黒い線の模様でつくる、小さなモダニズムの抽象図形にまとめます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-209"><img src="./assets/roster/209.jpg" alt="XXD Panel 209 · 折り目紙の四角枠・部分トリミング・画廊の月報" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-209"><strong>209</strong> · 折り目紙の四角枠・部分トリミング・画廊の月報</a><br><sub>写真を紙面の小さな画像にまとめ、アーカイブ風の短いキャプションを添えると、丁寧に保存された写真集の1ページのようです。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-210"><img src="./assets/roster/210.jpg" alt="XXD Panel 210 · 一角のミニチュア・写真コラージュ・航空書簡" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-210"><strong>210</strong> · 一角のミニチュア・写真コラージュ・航空書簡</a><br><sub>写真の被写体を小さなフォトモンタージュに縮め、冷たい青の手描き線や小さな泡、記号を添えます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-211"><img src="./assets/roster/211.jpg" alt="XXD Panel 211 · 澄んだ色面の風景・フラットな図形表現・旅行ガイド" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-211"><strong>211</strong> · 澄んだ色面の風景・フラットな図形表現・旅行ガイド</a><br><sub>写真を小さな幾何学の色面による図形にまとめ、主役の正体や素材、季節に合わせて色を選びます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-212"><img src="./assets/roster/212.jpg" alt="XXD Panel 212 · 純白の小彫刻・建築ボリュームスタディ・美術館の展示パネル" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-212"><strong>212</strong> · 純白の小彫刻・建築ボリュームスタディ・美術館の展示パネル</a><br><sub>写真の主役を、小さな白いコンセプトモデルにまとめ、広大な余白に浮かべます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-213"><img src="./assets/roster/213.jpg" alt="XXD Panel 213 · 藍の小景・広い余白・古い茶缶のシール" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-213"><strong>213</strong> · 藍の小景・広い余白・古い茶缶のシール</a><br><sub>写真に写る気分や関係を、暖かみのある古紙に寒色の単色線画で描く、詩的な小品へとまとめます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-214"><img src="./assets/roster/214.jpg" alt="XXD Panel 214 · カラフルな小島・パステルのかすれ塗り・白磁の菓子皿" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-214"><strong>214</strong> · カラフルな小島・パステルのかすれ塗り・白磁の菓子皿</a><br><sub>写真を、広い白い紙の上に、本来の色を残した粗い切り紙の小さなイラストとして描きます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-215"><img src="./assets/roster/215.jpg" alt="XXD Panel 215 · 浮遊する灰白の塊・軸測図解・デザイン講義ノート" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-215"><strong>215</strong> · 浮遊する灰白の塊・軸測図解・デザイン講義ノート</a><br><sub>写真の主役を白灰色の精密な軸測図解に描き、1か所だけ黄土色を添えます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-216"><img src="./assets/roster/216.jpg" alt="XXD Panel 216 · 片寄せ単色ブロック・大きな余白・フィルム現像袋" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-216"><strong>216</strong> · 片寄せ単色ブロック・大きな余白・フィルム現像袋</a><br><sub>写真を、広い暖色の紙面に刷られた、ごく小さな単色の印刷ブロックへと凝縮します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-217"><img src="./assets/roster/217.jpg" alt="XXD Panel 217 · 白ふち切り抜き・ミクストメディアコラージュ・宿の写真壁" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-217"><strong>217</strong> · 白ふち切り抜き・ミクストメディアコラージュ・宿の写真壁</a><br><sub>写真の主役を切り抜き、手描きの落書きや紙片を添えて、明るい雑誌風コラージュに仕上げます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-218"><img src="./assets/roster/218.jpg" alt="XXD Panel 218 · 毛羽立つ小景・手作り羊毛フェルト・昼寝の小さな毛布" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-218"><strong>218</strong> · 毛羽立つ小景・手作り羊毛フェルト・昼寝の小さな毛布</a><br><sub>写真を小さな絵本の一場面にまとめ、柔らかな手作りの羊毛フェルトで形にします。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-219"><img src="./assets/roster/219.jpg" alt="XXD Panel 219 · 差し色スケッチ・色鉛筆の部分着彩・英語のひと言カード" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-219"><strong>219</strong> · 差し色スケッチ・色鉛筆の部分着彩・英語のひと言カード</a><br><sub>写真を旅の手帳に描いた黒いスケッチにし、色鉛筆で数か所だけ色を添えます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-220"><img src="./assets/roster/220.jpg" alt="XXD Panel 220 · クレヨンの落書き・部分着彩・キャンバストート" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-220"><strong>220</strong> · クレヨンの落書き・部分着彩・キャンバストート</a><br><sub>写真を、丸みのあるゆるい線で描き、ところどころだけ色を添えたかわいい手描きの落書きにします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-221"><img src="./assets/roster/221.jpg" alt="XXD Panel 221 · かすれた墨の輪郭・木版画・文人風の花箋" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-221"><strong>221</strong> · かすれた墨の輪郭・木版画・文人風の花箋</a><br><sub>写真を小さな印章のような現代中国風の特色版画にまとめ、まわりに東洋的な余白を広く取ります。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-222"><img src="./assets/roster/222.jpg" alt="XXD Panel 222 · オレンジの大文字・機能別の色分け・芸術祭のエンブレム" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-222"><strong>222</strong> · オレンジの大文字・機能別の色分け・芸術祭のエンブレム</a><br><sub>写真の主役を、文字と幾何学的なブロックで組み立てた小さなカラフルなランドマークに変えます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-223"><img src="./assets/roster/223.jpg" alt="XXD Panel 223 · 散らばる墨の小図・木版画・博物図鑑" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-223"><strong>223</strong> · 散らばる墨の小図・木版画・博物図鑑</a><br><sub>写真を、互いにつながらない小さな木版画風の図版に分け、古い博物図鑑の挿絵のように見せます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-224"><img src="./assets/roster/224.jpg" alt="XXD Panel 224 · 磁器片で組む主役・露胎と隙間・朱印の小箋" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-224"><strong>224</strong> · 磁器片で組む主役・露胎と隙間・朱印の小箋</a><br><sub>写真の主役を中国の磁器のかけらで組み直し、隙間やひびを残し、磁器の白を広く残します。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-225"><img src="./assets/roster/225.jpg" alt="XXD Panel 225 · 付箋とクリップ・ミクストメディアコラージュ・ムードボード" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-225"><strong>225</strong> · 付箋とクリップ・ミクストメディアコラージュ・ムードボード</a><br><sub>付箋やクリップ、テープ、紙片を使って、写真を1枚のビジュアル日記に仕立て直します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-226"><img src="./assets/roster/226.jpg" alt="XXD Panel 226 · 焼き色ビスケット・アイシング浅浮き彫り・焼き菓子の手土産" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-226"><strong>226</strong> · 焼き色ビスケット・アイシング浅浮き彫り・焼き菓子の手土産</a><br><sub>写真の主役と風景を一緒に、つや消しで丸みのある、小さなアイシングクッキーの浅浮き彫りにします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-227"><img src="./assets/roster/227.jpg" alt="XXD Panel 227 · 色糸の厚い縁かがり・埋め縫い刺繍・調査隊ワッペン" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-227"><strong>227</strong> · 色糸の厚い縁かがり・埋め縫い刺繍・調査隊ワッペン</a><br><sub>写真を、縁かがりとサテンステッチの文字、短い番号を添えたミシン刺繍のミッションパッチ1枚に仕立てます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-228"><img src="./assets/roster/228.jpg" alt="XXD Panel 228 · 毛羽立つ紙もの・切り紙コラージュ・マルシェのミニ版画" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-228"><strong>228</strong> · 毛羽立つ紙もの・切り紙コラージュ・マルシェのミニ版画</a><br><sub>写真を、独立系書店で見かけるような手作りの紙ものに仕立てます。素朴な切り紙と少量の特色を使います。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-229"><img src="./assets/roster/229.jpg" alt="XXD Panel 229 · パステル小静物・ガッシュのかすれ塗り・クッキングシート" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-229"><strong>229</strong> · パステル小静物・ガッシュのかすれ塗り・クッキングシート</a><br><sub>写真の魂を、小さく丸みのある、静かで懐かしいパステルカラーの新民芸風イラストに凝縮します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-230"><img src="./assets/roster/230.jpg" alt="XXD Panel 230 · 単色の密な横線・図地反転・啓発リーフレット" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-230"><strong>230</strong> · 単色の密な横線・図地反転・啓発リーフレット</a><br><sub>密な手描きの短い線で主役を巨大な白いシルエットとして残し、そばにごく小さな人を1人だけ立たせています。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-231"><img src="./assets/roster/231.jpg" alt="XXD Panel 231 · 斜めの英語短文・色鉛筆の平塗り・文具の小さな下敷き" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-231"><strong>231</strong> · 斜めの英語短文・色鉛筆の平塗り・文具の小さな下敷き</a><br><sub>写真を、小さくまとまったゆるい色合いの手描きの絵にします。揺れる輪郭線、マーカーと色鉛筆を使い、四方にたっぷり余白を残します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-232"><img src="./assets/roster/232.jpg" alt="XXD Panel 232 · セージの丘・シルクスクリーンの重ね刷り・ポケット本の表紙" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-232"><strong>232</strong> · セージの丘・シルクスクリーンの重ね刷り・ポケット本の表紙</a><br><sub>写真を、静かに広がる横長の色帯の風景へと圧縮し、人影はごく小さな句読点のように添えます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-233"><img src="./assets/roster/233.jpg" alt="XXD Panel 233 · 色糸のミニレリーフ・手仕事のタフティング・タペストリー" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-233"><strong>233</strong> · 色糸のミニレリーフ・手仕事のタフティング・タペストリー</a><br><sub>写真を、明るい色のループパイル糸を使った小さな壁掛け作品数点に作り直し、淡い無地の背景に散らします。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-234"><img src="./assets/roster/234.jpg" alt="XXD Panel 234 · 明快なベタ塗り・非対称グリッド・デザイン提案ボード" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-234"><strong>234</strong> · 明快なベタ塗り・非対称グリッド・デザイン提案ボード</a><br><sub>写真を、純色のベタ塗り、角丸モジュール、細い線、大きな余白でまとめた、若々しいデジタルエディトリアルのキービジュアルに仕立てます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-235"><img src="./assets/roster/235.jpg" alt="XXD Panel 235 · ミントレースの白皿・ドット絵・料理メニュー" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-235"><strong>235</strong> · ミントレースの白皿・ドット絵・料理メニュー</a><br><sub>写真をミント色の夢の中のピクセル料理バッジに変えます。中心はくっきり、まわりは白へ淡く溶けていきます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-236"><img src="./assets/roster/236.jpg" alt="XXD Panel 236 · 黒灰の幾何ブロック・余白の切り抜き・施設案内ピクト" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-236"><strong>236</strong> · 黒灰の幾何ブロック・余白の切り抜き・施設案内ピクト</a><br><sub>写真を中央のごく小さな白黒の幾何学記号ひとつにまとめ、周囲を途切れない白で満たします。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-237"><img src="./assets/roster/237.jpg" alt="XXD Panel 237 · 青と緑のバブル落書き・白ふち型抜き・Y2Kプリクラ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-237"><strong>237</strong> · 青と緑のバブル落書き・白ふち型抜き・Y2Kプリクラ</a><br><sub>同じ被写体を白ふちのシール数枚に分けて、淡いグレーがかった紫のneo-Y2K ZINEのページに散らします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-238"><img src="./assets/roster/238.jpg" alt="XXD Panel 238 · 炭黒の小さな縮図・素朴なガッシュ・絵本の裏表紙" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-238"><strong>238</strong> · 炭黒の小さな縮図・素朴なガッシュ・絵本の裏表紙</a><br><sub>写真を、小さくか弱く、少し影のあるガッシュの絵本の絵に仕立てます。まわりはほとんど余白です。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-239"><img src="./assets/roster/239.jpg" alt="XXD Panel 239 · 太く丸い文字・リソグラフの重ね刷り・サークルのチラシ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-239"><strong>239</strong> · 太く丸い文字・リソグラフの重ね刷り・サークルのチラシ</a><br><sub>写真を、大きな文字を図形にした実験的なリソグラフポスターに仕上げます。網点と版ズレを重ね、生成り色の紙に刷ります。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-240"><img src="./assets/roster/240.jpg" alt="XXD Panel 240 · 片隅のクレヨン落書き・あえて描ききらない・ざら紙の日記帳" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-240"><strong>240</strong> · 片隅のクレヨン落書き・あえて描ききらない・ざら紙の日記帳</a><br><sub>写真を、描きかけのクレヨンの日記ページに仕立てます。小さな主役、暖かな土色、たっぷりの余白。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-241"><img src="./assets/roster/241.jpg" alt="XXD Panel 241 · 白黒の残像・手描き細線で補完・残片修復ノート" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-241"><strong>241</strong> · 白黒の残像・手描き細線で補完・残片修復ノート</a><br><sub>主役を詩的な標本ページに仕立てます。一部は精密な白黒写真で、欠けた部分には余白の中に繊細な手描きの輪郭を添えます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-242"><img src="./assets/roster/242.jpg" alt="XXD Panel 242 · 深緑地の明るい色面・オイルパステルの重ね塗り・玄関の黒板" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-242"><strong>242</strong> · 深緑地の明るい色面・オイルパステルの重ね塗り・玄関の黒板</a><br><sub>写真の中のありふれたものを、深い色のマットな地に、子どもらしい護符として中央に描きます。護符はキャンディカラーのシルエットにします。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-243"><img src="./assets/roster/243.jpg" alt="XXD Panel 243 · 青いボールペン・クロスハッチング・横罫ノート" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-243"><strong>243</strong> · 青いボールペン・クロスハッチング・横罫ノート</a><br><sub>写真を青いボールペンで横罫ノートの1ページに描き、クロスハッチングに濃淡をつけて、描く途中の跡も残します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-244"><img src="./assets/roster/244.jpg" alt="XXD Panel 244 · 散る細い墨線・水彩のにじみ・手書きの便箋" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-244"><strong>244</strong> · 散る細い墨線・水彩のにじみ・手書きの便箋</a><br><sub>写真を、個人的なノートにさっと描いた一筆のようにまとめます。小さなモチーフ、途切れ途切れの墨線、薄い水彩を少し。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-245"><img src="./assets/roster/245.jpg" alt="XXD Panel 245 · マットなパステル色面・ガッシュのドライブラシ・絵本の挿絵" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-245"><strong>245</strong> · マットなパステル色面・ガッシュのドライブラシ・絵本の挿絵</a><br><sub>写真を静かな記憶の1ページに変えます。丸みのある形に簡略化した小さなモチーフを、広い白い紙の上に描きます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-246"><img src="./assets/roster/246.jpg" alt="XXD Panel 246 · 大きな色円を背に・構成主義コラージュ・展覧会ポスター" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-246"><strong>246</strong> · 大きな色円を背に・構成主義コラージュ・展覧会ポスター</a><br><sub>写真の中のひとつの主題を、幾何学的な色面、構造線、大きな余白で構成したコンセプトポスターに仕立てます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-247"><img src="./assets/roster/247.jpg" alt="XXD Panel 247 · 起毛紙の淡彩画・片隅の小品構図・絵本の見返し" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-247"><strong>247</strong> · 起毛紙の淡彩画・片隅の小品構図・絵本の見返し</a><br><sub>写真の中のひとつの姿を、色鉛筆と水彩で描いた絵本の小品に仕立てます。まわりには大きな余白を残します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-248"><img src="./assets/roster/248.jpg" alt="XXD Panel 248 · 水彩のにじみ・淡墨線画・海を越える便り" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-248"><strong>248</strong> · 水彩のにじみ・淡墨線画・海を越える便り</a><br><sub>写真のすべてを描くのではなく、見たあとに心に残る印象だけを描きます。淡墨と淡い水彩で綴る、旅の手記の1ページです。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-249"><img src="./assets/roster/249.jpg" alt="XXD Panel 249 · 霧の淡彩風景・ディザリング・懐かしのスクリーンセーバー" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-249"><strong>249</strong> · 霧の淡彩風景・ディザリング・懐かしのスクリーンセーバー</a><br><sub>写真の一瞬を、レトロゲームの世界の静かなひとコマにします。低解像度で、やわらかな色面と広い余白を生かします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-250"><img src="./assets/roster/250.jpg" alt="XXD Panel 250 · 晴れ空と暖かな太陽・幾何学のベタ塗り・不動産パンフレット" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-250"><strong>250</strong> · 晴れ空と暖かな太陽・幾何学のベタ塗り・不動産パンフレット</a><br><sub>写真の中の風景を、抽象的な建築の輪郭、幾何学の色面、静かな余白へとまとめます。</sub></td>
  </tr>
</table>

</details>

<details>
<summary><strong>251–300</strong></summary>

<table>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-251"><img src="./assets/roster/251.jpg" alt="XXD Panel 251 · 白いすき間の色マス・デジタルモザイク・生物の記録簿" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-251"><strong>251</strong> · 白いすき間の色マス・デジタルモザイク・生物の記録簿</a><br><sub>写真の主役をグリッド上のピクセルでできた生命の記号に圧縮し、未来に保存された自然標本のように見せます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-252"><img src="./assets/roster/252.jpg" alt="XXD Panel 252 · ピンクほっぺの笑顔・手描きの擬人化・筆箱の内ぶた" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-252"><strong>252</strong> · ピンクほっぺの笑顔・手描きの擬人化・筆箱の内ぶた</a><br><sub>写真の中の主役を、丸くてやわらかな手帳用の小さなステッカー1枚に仕立て、まわりに静かな余白を残します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-253"><img src="./assets/roster/253.jpg" alt="XXD Panel 253 · やわらかな色の大円・幾何学フラット・ブランド理念の壁" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-253"><strong>253</strong> · やわらかな色の大円・幾何学フラット・ブランド理念の壁</a><br><sub>写真のテーマを澄んだ色面のフラットな記号に凝縮し、物語を感じさせる視覚の鍵のように見せます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-254"><img src="./assets/roster/254.jpg" alt="XXD Panel 254 · 青灰の方形片・幾何学的な分解・建築分析図" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-254"><strong>254</strong> · 青灰の方形片・幾何学的な分解・建築分析図</a><br><sub>写真の主役を半透明の幾何学的な断片に分け、広大な余白に浮かべます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-255"><img src="./assets/roster/255.jpg" alt="XXD Panel 255 · ギザギザの白ふち・色鉛筆の手描き・旅の切手" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-255"><strong>255</strong> · ギザギザの白ふち・色鉛筆の手描き・旅の切手</a><br><sub>写真の一瞬を小さな旅の記念切手に閉じ込め、まわりには広い余白を残します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-256"><img src="./assets/roster/256.jpg" alt="XXD Panel 256 · 素朴な静物1点・手貼り金箔・民芸展の招待状" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-256"><strong>256</strong> · 素朴な静物1点・手貼り金箔・民芸展の招待状</a><br><sub>写真を、中央に置いた素朴な民芸の小さな絵に仕立てます。主役はひとつ、感情はひとつ、金箔をほんの少し。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-257"><img src="./assets/roster/257.jpg" alt="XXD Panel 257 · 途切れる細線の輪郭・極端な余白・和室の紙屏風" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-257"><strong>257</strong> · 途切れる細線の輪郭・極端な余白・和室の紙屏風</a><br><sub>写真の主役を、ごく細く少し不規則な1本の線にまとめ、広い余白に浮かべます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-258"><img src="./assets/roster/258.jpg" alt="XXD Panel 258 · 半溶けクリームの塊・余白を活かす構図・石けんギフトの箱" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-258"><strong>258</strong> · 半溶けクリームの塊・余白を活かす構図・石けんギフトの箱</a><br><sub>写真の主役を極小のやわらかなクリーム彫刻に形づくり、クリーム色の広々とした空間に浮かべます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-259"><img src="./assets/roster/259.jpg" alt="XXD Panel 259 · 生成りの繊維紙・探り描きの重ね線・抜き書き帳" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-259"><strong>259</strong> · 生成りの繊維紙・探り描きの重ね線・抜き書き帳</a><br><sub>写真の主役を、古典詩の草稿の一ページのように、完璧ではない墨線で描き直します。何年もたってから、記憶をたどって描いた一瞬のようです。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-260"><img src="./assets/roster/260.jpg" alt="XXD Panel 260 · 細線と円形の印・幾何学的な再構成・線香箱" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-260"><strong>260</strong> · 細線と円形の印・幾何学的な再構成・線香箱</a><br><sub>写真を幾何学的な記号でできた記憶の地図にまとめます。主役は小さく、まわりには大きく余白を取ります。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-261"><img src="./assets/roster/261.jpg" alt="XXD Panel 261 · 半幅の色鉛筆画・余白を活かした構図・民宿の思い出ノート" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-261"><strong>261</strong> · 半幅の色鉛筆画・余白を活かした構図・民宿の思い出ノート</a><br><sub>その場所そのものではなく、そこに残った感覚を描きます。色鉛筆とクレヨンで描く、小さな記憶です。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-262"><img src="./assets/roster/262.jpg" alt="XXD Panel 262 · パーフォレーション付き1コマ・フィルム枠・試写室サンプル" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-262"><strong>262</strong> · パーフォレーション付き1コマ・フィルム枠・試写室サンプル</a><br><sub>写真の主役を低彩度の古い映画の残像のような一コマにして、広い余白に静かに浮かべます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-263"><img src="./assets/roster/263.jpg" alt="XXD Panel 263 · 目打ち切手・版画の刻線・記念初日カバー" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-263"><strong>263</strong> · 目打ち切手・版画の刻線・記念初日カバー</a><br><sub>写真の主役を小さな記念切手にまとめ、しまっておきたくなる文化の品のように見せます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-264"><img src="./assets/roster/264.jpg" alt="XXD Panel 264 · かすれクレヨン・ラフスケッチ・自分だけの落書き帳" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-264"><strong>264</strong> · かすれクレヨン・ラフスケッチ・自分だけの落書き帳</a><br><sub>写真を、描きかけでも気持ちがたっぷり詰まった素朴な線画として、自分だけのスケッチブックの1ページに収めます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-265"><img src="./assets/roster/265.jpg" alt="XXD Panel 265 · 細枝の小さな花環・水彩の手描き・花屋の封緘ラベル" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-265"><strong>265</strong> · 細枝の小さな花環・水彩の手描き・花屋の封緘ラベル</a><br><sub>写真の主役を花や葉に囲まれた小さなエンブレムにまとめ、そっと残された個人的な印のように仕上げます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-266"><img src="./assets/roster/266.jpg" alt="XXD Panel 266 · まだらシルエット・記号的なデフォルメ・コットン紙のタグ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-266"><strong>266</strong> · まだらシルエット・記号的なデフォルメ・コットン紙のタグ</a><br><sub>写真の主役を小さくシンプルな記号にまとめ、文化施設やブランドのロゴのように仕上げます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-267"><img src="./assets/roster/267.jpg" alt="XXD Panel 267 · 毛羽立つ布片・並縫い・布地見本カード" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-267"><strong>267</strong> · 毛羽立つ布片・並縫い・布地見本カード</a><br><sub>写真の主役を小さな布のバッジに仕立てます。デニム、縫い目、パッチワーク、ほつれた端。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-268"><img src="./assets/roster/268.jpg" alt="XXD Panel 268 · 極小のしるし・記号的なデフォルメ・コレクションラベル" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-268"><strong>268</strong> · 極小のしるし・記号的なデフォルメ・コレクションラベル</a><br><sub>写真の主役を、ごく小さく静かな記号にまとめ、個人のコレクションに添える印のように見せます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-269"><img src="./assets/roster/269.jpg" alt="XXD Panel 269 · 点線の円で囲んだ器物・ハーフトーンの網点・実験記録票" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-269"><strong>269</strong> · 点線の円で囲んだ器物・ハーフトーンの網点・実験記録票</a><br><sub>写真の主役を、実験ノートにある小さなコンセプト記号に変えます。墨線、網点、少しの色を使います。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-270"><img src="./assets/roster/270.jpg" alt="XXD Panel 270 · 単色の円紋・木版画・金石印譜" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-270"><strong>270</strong> · 単色の円紋・木版画・金石印譜</a><br><sub>写真の主役を東洋の印章のような小さなトーテムにまとめます。小さく厳かに、まわりには広い余白を取ります。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-271"><img src="./assets/roster/271.jpg" alt="XXD Panel 271 · 紙白を見せるバッジ・シルクスクリーン・リネンの織りラベル" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-271"><strong>271</strong> · 紙白を見せるバッジ・シルクスクリーン・リネンの織りラベル</a><br><sub>写真の主役を、民芸版画風の小さな個人の徽章にまとめます。輪郭ひとつ、特色を数色、紙の上のインク。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-272"><img src="./assets/roster/272.jpg" alt="XXD Panel 272 · 黒い小キャラ・手描きの簡略画・作家のサイン入り絵" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-272"><strong>272</strong> · 黒い小キャラ・手描きの簡略画・作家のサイン入り絵</a><br><sub>写真の主役を、少し表情や気分のある白黒の手描きキャラクターにします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-273"><img src="./assets/roster/273.jpg" alt="XXD Panel 273 · 枝葉の金円枠・アールヌーヴォー線画・荘園紋章" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-273"><strong>273</strong> · 枝葉の金円枠・アールヌーヴォー線画・荘園紋章</a><br><sub>写真の主役を、アールヌーヴォーの細線で描く紋章にまとめ、色は1色だけ差します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-274"><img src="./assets/roster/274.jpg" alt="XXD Panel 274 · キャンディ色の線・黒地のクレヨン線画・スクラッチシート" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-274"><strong>274</strong> · キャンディ色の線・黒地のクレヨン線画・スクラッチシート</a><br><sub>黒い紙に、光を帯びた色とりどりのクレヨン線で写真の主役を小さなマークに描きます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-275"><img src="./assets/roster/275.jpg" alt="XXD Panel 275 · ふちなし小景・ドライブラシのベタ塗り・珈琲豆の紙袋" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-275"><strong>275</strong> · ふちなし小景・ドライブラシのベタ塗り・珈琲豆の紙袋</a><br><sub>写真の主役を、丸みのある少し不器用な手作りの小さなバッジに仕立てます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-276"><img src="./assets/roster/276.jpg" alt="XXD Panel 276 · 鉛色の補助線・複合投影・記録図面" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-276"><strong>276</strong> · 鉛色の補助線・複合投影・記録図面</a><br><sub>写真の構造をほどき、極細の線を重ねて、未完成の空間研究へと仕立てます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-277"><img src="./assets/roster/277.jpg" alt="XXD Panel 277 · 浮かぶ小さな色面・幾何学的な単純化・ブランドロゴのラフ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-277"><strong>277</strong> · 浮かぶ小さな色面・幾何学的な単純化・ブランドロゴのラフ</a><br><sub>写真の主役を、幾何学的なシルエットと平らな色面を組み合わせた、モダニズムの小さなシンボルにまとめます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-278"><img src="./assets/roster/278.jpg" alt="XXD Panel 278 · 色数を絞った色面・シルクスクリーンの重ね刷り・手土産の箱" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-278"><strong>278</strong> · 色数を絞った色面・シルクスクリーンの重ね刷り・手土産の箱</a><br><sub>写真の主役を、幾何学的な色面で組んだ、シルクスクリーン風の小さな切り紙の印にします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-279"><img src="./assets/roster/279.jpg" alt="XXD Panel 279 · 色面に円弧を重ねた図・幾何学的な分解・校正刷り" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-279"><strong>279</strong> · 色面に円弧を重ねた図・幾何学的な分解・校正刷り</a><br><sub>写真の主役を、幾何学モジュールと細い線、小さな番号でできたポストデジタルの抽象的なシンボルに凝縮します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-280"><img src="./assets/roster/280.jpg" alt="XXD Panel 280 · 小さなピクセルバッジ・スイスグリッド・測定記録票" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-280"><strong>280</strong> · 小さなピクセルバッジ・スイスグリッド・測定記録票</a><br><sub>写真の主役を、記録ページに収まる小さな低解像度のピクセルバッジにまとめ、信号色をひとつだけ灯します。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-281"><img src="./assets/roster/281.jpg" alt="XXD Panel 281 · 平たい小物・ミニマルな擬人化・コットンTシャツ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-281"><strong>281</strong> · 平たい小物・ミニマルな擬人化・コットンTシャツ</a><br><sub>写真の主役を、平たく暗い色で、無表情なのに少し生き物らしさのある小さな象形にします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-282"><img src="./assets/roster/282.jpg" alt="XXD Panel 282 · 淡彩のもや・半透明の重なり・顕微鏡用スライドガラス" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-282"><strong>282</strong> · 淡彩のもや・半透明の重なり・顕微鏡用スライドガラス</a><br><sub>写真の主役を、半透明の重なりと乳白色のパステルカラーで、小さな抽象シンボルへとやわらかく変えます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-283"><img src="./assets/roster/283.jpg" alt="XXD Panel 283 · 太い円環・色数を絞った重ね刷り・宇宙ミッションのワッペン" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-283"><strong>283</strong> · 太い円環・色数を絞った重ね刷り・宇宙ミッションのワッペン</a><br><sub>写真の主役を、宇宙時代のどこかの機関が正式に発行したかのようなバッジに仕立てます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-284"><img src="./assets/roster/284.jpg" alt="XXD Panel 284 · 太陽と月の円章・ハーフトーン印刷・探査基地プレート" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-284"><strong>284</strong> · 太陽と月の円章・ハーフトーン印刷・探査基地プレート</a><br><sub>写真の主役を軌道状の幾何学的な枠に収め、寒色と暖色がぶつかり合うミニチュアの記念碑のように仕上げます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-285"><img src="./assets/roster/285.jpg" alt="XXD Panel 285 · 深い青の円枠・特色のハードエッジ刷り・探検隊のエンブレム" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-285"><strong>285</strong> · 深い青の円枠・特色のハードエッジ刷り・探検隊のエンブレム</a><br><sub>写真の主役を、太い輪郭と網点インクで刷った、科学記念章風の切手に仕上げます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-286"><img src="./assets/roster/286.jpg" alt="XXD Panel 286 · 星と月のリボンの輪・リソグラフ印刷・夢のオラクルカード" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-286"><strong>286</strong> · 星と月のリボンの輪・リソグラフ印刷・夢のオラクルカード</a><br><sub>写真の中からいちばん残したいイメージをひとつ選び、軽やかで少し不思議なパステル色の小さな紋章にします。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-287"><img src="./assets/roster/287.jpg" alt="XXD Panel 287 · ざら紙のミニチュア小物・ガッシュ・手作りの吊り札" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-287"><strong>287</strong> · ざら紙のミニチュア小物・ガッシュ・手作りの吊り札</a><br><sub>写真の主役を、広い白い紙の上に描かれたとても小さな生きものひとつにまとめます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-288"><img src="./assets/roster/288.jpg" alt="XXD Panel 288 · 星形の光と円環・銅版画風の刻線・博物誌の図版" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-288"><strong>288</strong> · 星形の光と円環・銅版画風の刻線・博物誌の図版</a><br><sub>写真の主役を、古代の学者が記録したような、羊皮紙色の地に細い刻線で描く小さな研究徽章へとまとめます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-289"><img src="./assets/roster/289.jpg" alt="XXD Panel 289 · 小さな民芸シンボル・ガッシュのドライブラシ・雑貨の吊り札" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-289"><strong>289</strong> · 小さな民芸シンボル・ガッシュのドライブラシ・雑貨の吊り札</a><br><sub>写真の主役を、特徴をひとつ大きくした、手刷り風の素朴な民芸シンボルひとつにまとめます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-290"><img src="./assets/roster/290.jpg" alt="XXD Panel 290 · 麻紙の小物・手刷り版画の重ね刷り・雑貨の封かんシール" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-290"><strong>290</strong> · 麻紙の小物・手刷り版画の重ね刷り・雑貨の封かんシール</a><br><sub>写真の主役を、輪郭が震え、色あせた昔の絵本に出てくる民間の小さな記号にします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-291"><img src="./assets/roster/291.jpg" alt="XXD Panel 291 · 毛羽立つクレヨン画・クレヨンのかすれ塗り・子どもの画帳" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-291"><strong>291</strong> · 毛羽立つクレヨン画・クレヨンのかすれ塗り・子どもの画帳</a><br><sub>写真の主役を、丸くてやわらかな、童話のキャラクターを思わせる小さなトーテムにまとめます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-292"><img src="./assets/roster/292.jpg" alt="XXD Panel 292 · 宙に浮く小物・クレヨンのかすれ塗り・厚紙のコースター" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-292"><strong>292</strong> · 宙に浮く小物・クレヨンのかすれ塗り・厚紙のコースター</a><br><sub>写真の主役を、記憶をたどってさっと描いたような小さな感情アイコンにします。手帳にそっと残す目印のようです。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-293"><img src="./assets/roster/293.jpg" alt="XXD Panel 293 · 丸い日用品・クレヨンのかすれ塗り・ホーローの小皿" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-293"><strong>293</strong> · 丸い日用品・クレヨンのかすれ塗り・ホーローの小皿</a><br><sub>写真の主役を、古い紙に押した、少し不器用でちょっと表情のある詩的な小さなスタンプにします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-294"><img src="./assets/roster/294.jpg" alt="XXD Panel 294 · 小さな黒線のかたまり・太線の重ね描き・白いスケッチ用紙" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-294"><strong>294</strong> · 小さな黒線のかたまり・太線の重ね描き・白いスケッチ用紙</a><br><sub>写真からごく小さな白黒の個人的な記号をひとつだけ残し、画面のほとんどを余白にします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-295"><img src="./assets/roster/295.jpg" alt="XXD Panel 295 · 丸みのある小さな記号・かすれ塗り・ジャム瓶の紙ラベル" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-295"><strong>295</strong> · 丸みのある小さな記号・かすれ塗り・ジャム瓶の紙ラベル</a><br><sub>写真の主役を、丸みがあって少しバランスを崩した、あたたかくて少し不器用な自分だけの小さなマークにします。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-296"><img src="./assets/roster/296.jpg" alt="XXD Panel 296 · 途切れた墨の跡・枯れ筆のかすれ・私印の下絵" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-296"><strong>296</strong> · 途切れた墨の跡・枯れ筆のかすれ・私印の下絵</a><br><sub>写真の主役を、速さと向きのある木炭や墨のひと筆の跡にまとめます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-297"><img src="./assets/roster/297.jpg" alt="XXD Panel 297 · 途切れた木炭線・閉合の法則・器に添えるしおり" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-297"><strong>297</strong> · 途切れた木炭線・閉合の法則・器に添えるしおり</a><br><sub>写真の被写体を、輪郭が途切れ、見る人が自分で形を補う視覚的な暗号にまとめます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-298"><img src="./assets/roster/298.jpg" alt="XXD Panel 298 · かすれた炭の跡・記号的なデフォルメ・ギャラリーの作品札" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-298"><strong>298</strong> · かすれた炭の跡・記号的なデフォルメ・ギャラリーの作品札</a><br><sub>写真の主役を、木炭とグラファイト、墨の跡が残す半抽象の小さな印にまとめます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-299"><img src="./assets/roster/299.jpg" alt="XXD Panel 299 · 欠けた黒い影・白黒二値化・古いコピー" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-299"><strong>299</strong> · 欠けた黒い影・白黒二値化・古いコピー</a><br><sub>写真の主役を、何度もコピーされて元に戻しきれない白黒の記録の断片にします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-300"><img src="./assets/roster/300.jpg" alt="XXD Panel 300 · 散りかけた黒い影・誤差拡散ディザリング・古い記録カード" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-300"><strong>300</strong> · 散りかけた黒い影・誤差拡散ディザリング・古い記録カード</a><br><sub>純黒と純白だけで写真の主役を余白から切り抜き、縁が散っていく小さな印に仕上げます。</sub></td>
  </tr>
</table>

</details>

<details>
<summary><strong>301–350</strong></summary>

<table>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-301"><img src="./assets/roster/301.jpg" alt="XXD Panel 301 · 白黒ドット・粗いディザリング・古いフロッピーラベル" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-301"><strong>301</strong> · 白黒ドット・粗いディザリング・古いフロッピーラベル</a><br><sub>写真のいちばん目を引く特徴を、古いコンピューターに残されたような匿名の白黒デジタルトーテムに仕立てます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-302"><img src="./assets/roster/302.jpg" alt="XXD Panel 302 · クレヨンのラフな印・民芸風の記号化・雑貨店のステッカー" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-302"><strong>302</strong> · クレヨンのラフな印・民芸風の記号化・雑貨店のステッカー</a><br><sub>元の写真を残したまま、主役をあたたかく、少しユーモラスなネオナイーブ風の手作りエンブレムにまとめます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-303"><img src="./assets/roster/303.jpg" alt="XXD Panel 303 · 幾何ブロックのベタ塗り・余白の切り抜き・ブランドの名刺" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-303"><strong>303</strong> · 幾何ブロックのベタ塗り・余白の切り抜き・ブランドの名刺</a><br><sub>元の写真を残し、主役を写真から切り離しても成り立つ幾何学的なマークに抽象化します。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-304"><img src="./assets/roster/304.jpg" alt="XXD Panel 304 · 弧線をまとう色面・ミニマル構成・美術館ロゴ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-304"><strong>304</strong> · 弧線をまとう色面・ミニマル構成・美術館ロゴ</a><br><sub>元の写真を残し、主役の雰囲気を、有機的な形と幾何学的な形が引き合う抽象的なトーテム1つに凝縮します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-305"><img src="./assets/roster/305.jpg" alt="XXD Panel 305 · 白ふちの太い輪郭・シルクスクリーンの重ね刷り・綿麻のれん" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-305"><strong>305</strong> · 白ふちの太い輪郭・シルクスクリーンの重ね刷り・綿麻のれん</a><br><sub>元の写真を残し、主役を小さくしても見分けられる、切り絵のシルクスクリーン民芸シンボルに仕立てます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-306"><img src="./assets/roster/306.jpg" alt="XXD Panel 306 · 白線と色面・シルクスクリーンの重ね刷り・作業用エプロン" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-306"><strong>306</strong> · 白線と色面・シルクスクリーンの重ね刷り・作業用エプロン</a><br><sub>元の写真を残し、広い余白の紙面に民芸のシルエットをひとつだけ小さく置きます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-307"><img src="./assets/roster/307.jpg" alt="XXD Panel 307 · 色面の小さな印・クレヨンのかすれ塗り・道具の手入れ札" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-307"><strong>307</strong> · 色面の小さな印・クレヨンのかすれ塗り・道具の手入れ札</a><br><sub>元の写真を残したまま、心に残るひとときを、温かな暮らしの小さなシンボルに仕立てます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-308"><img src="./assets/roster/308.jpg" alt="XXD Panel 308 · 素朴な色面・シルクスクリーンの重ね刷り・民芸の窓飾り" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-308"><strong>308</strong> · 素朴な色面・シルクスクリーンの重ね刷り・民芸の窓飾り</a><br><sub>元の写真を残し、主役をどこかの土地から持ち帰ったような紙製の文化バッジに切り取ります。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-309"><img src="./assets/roster/309.jpg" alt="XXD Panel 309 · ひと筆足したマーク・見立て・茶碗の裏印" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-309"><strong>309</strong> · ひと筆足したマーク・見立て・茶碗の裏印</a><br><sub>元の写真はそのままに、主役を1か所だけ変えて、二度見すると別の意味が浮かぶ小さなマークにまとめます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-310"><img src="./assets/roster/310.jpg" alt="XXD Panel 310 · 大きな色面で包む・ネガティブスペース構図・劇場ポスター" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-310"><strong>310</strong> · 大きな色面で包む・ネガティブスペース構図・劇場ポスター</a><br><sub>元の写真を残し、大きな有機的な形でごく小さな明るい焦点を包み、写真の奥にある感情を描きます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-311"><img src="./assets/roster/311.jpg" alt="XXD Panel 311 · 粗い繊維紙・記号的なデフォルメ・旅の標本ラベル" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-311"><strong>311</strong> · 粗い繊維紙・記号的なデフォルメ・旅の標本ラベル</a><br><sub>元の写真を残し、主役を古い本や手作りのスタンプにあるような、小さな象形的な図柄にまとめます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-312"><img src="./assets/roster/312.jpg" alt="XXD Panel 312 · 粗い粒の色面・クレヨンのかすれ塗り・日記帳の挿絵" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-312"><strong>312</strong> · 粗い粒の色面・クレヨンのかすれ塗り・日記帳の挿絵</a><br><sub>写真はそのままに、主役を古い童話絵本に浮かぶ静かな記憶のスタンプにします。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-313"><img src="./assets/roster/313.jpg" alt="XXD Panel 313 · 色インクの小さなマーク・素朴な手描き・旅の紙コースター" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-313"><strong>313</strong> · 色インクの小さなマーク・素朴な手描き・旅の紙コースター</a><br><sub>元の写真を残し、主役を手帳に何度も描き直したような、自分だけの小さな記号にします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-314"><img src="./assets/roster/314.jpg" alt="XXD Panel 314 · かすれた淡彩・クレヨンのベタ塗り・手作り石けんの包み紙" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-314"><strong>314</strong> · かすれた淡彩・クレヨンのベタ塗り・手作り石けんの包み紙</a><br><sub>写真はそのまま残し、主役を古い絵本に残された小さな記憶の印にします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-315"><img src="./assets/roster/315.jpg" alt="XXD Panel 315 · 白抜け色面・手刷りシルクスクリーン・紙カップスリーブ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-315"><strong>315</strong> · 白抜け色面・手刷りシルクスクリーン・紙カップスリーブ</a><br><sub>元の写真を残しながら、輪郭・ポーズ・部分のいずれかを、切り紙とシルクスクリーンで民芸風の文化シンボルにまとめます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-316"><img src="./assets/roster/316.jpg" alt="XXD Panel 316 · フェルト小物・ミニマルな記号化・旅の思い出マグネット" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-316"><strong>316</strong> · フェルト小物・ミニマルな記号化・旅の思い出マグネット</a><br><sub>元の写真を残し、主役をフェルトやオーブン粘土で手びねりしたような、小さなコレクション彫刻に仕立てます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-317"><img src="./assets/roster/317.jpg" alt="XXD Panel 317 · 粗い縁の小さな徽章・手刷りシルクスクリーン・木柄の印章箱" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-317"><strong>317</strong> · 粗い縁の小さな徽章・手刷りシルクスクリーン・木柄の印章箱</a><br><sub>元の写真を残し、主役を丸みのある、少し不器用な、長く使われてきた民芸の小さなトーテムのようにまとめます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-318"><img src="./assets/roster/318.jpg" alt="XXD Panel 318 · 色鉛筆の小風景・ざら紙のベタ塗り・パン屋の紙袋" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-318"><strong>318</strong> · 色鉛筆の小風景・ざら紙のベタ塗り・パン屋の紙袋</a><br><sub>元の写真を生かし、そこにある暮らしの空気を、温かな絵本風の小さなマークにまとめます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-319"><img src="./assets/roster/319.jpg" alt="XXD Panel 319 · 景色と丸・オイルパステルのかすれ塗り・ざら紙の添え書き" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-319"><strong>319</strong> · 景色と丸・オイルパステルのかすれ塗り・ざら紙の添え書き</a><br><sub>元の写真を残し、白い紙に詩的な小さなシンボルをひとつ添えます。そこに、ほのかなもうひとつの意味も生まれます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-320"><img src="./assets/roster/320.jpg" alt="XXD Panel 320 · 黄土色の太陽・ガッシュのドライブラシ・ティーバッグの小袋" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-320"><strong>320</strong> · 黄土色の太陽・ガッシュのドライブラシ・ティーバッグの小袋</a><br><sub>元の写真を残し、主役をシルエット優先で輪郭が途切れてもよいキャラクターマークにまとめます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-321"><img src="./assets/roster/321.jpg" alt="XXD Panel 321 · 星と孤景・木版画・古紙のしおり" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-321"><strong>321</strong> · 星と孤景・木版画・古紙のしおり</a><br><sub>元の写真はそのままに、主役を古い植物図鑑や民俗図鑑に載る小さな図版のように墨で刷り上げます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-322"><img src="./assets/roster/322.jpg" alt="XXD Panel 322 · 色面の小風景・シルクスクリーン・スーツケース用ラベル" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-322"><strong>322</strong> · 色面の小風景・シルクスクリーン・スーツケース用ラベル</a><br><sub>元の写真を残し、主役を、まず形として目に映り、あとから何かがわかるミッドセンチュリー・モダンの幾何学的なシンボルに組み直します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-323"><img src="./assets/roster/323.jpg" alt="XXD Panel 323 · 繊維感のある紙・手描きの単線画・カフェのコースター" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-323"><strong>323</strong> · 繊維感のある紙・手描きの単線画・カフェのコースター</a><br><sub>元の写真を残し、主役を白い1本の線で質感のある紙に描き、小さなお店の看板のように仕上げます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-324"><img src="./assets/roster/324.jpg" alt="XXD Panel 324 · 毛羽立つ小さな風物・クレヨンのかすれ塗り・手作り護符" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-324"><strong>324</strong> · 毛羽立つ小さな風物・クレヨンのかすれ塗り・手作り護符</a><br><sub>元の写真を残し、大きな感情をお守りのような小さなものに閉じ込めます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-325"><img src="./assets/roster/325.jpg" alt="XXD Panel 325 · 粗い紙の暗色紋章・シルクスクリーンの版画・マッチ箱ラベル" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-325"><strong>325</strong> · 粗い紙の暗色紋章・シルクスクリーンの版画・マッチ箱ラベル</a><br><sub>元の写真を残し、主役を時間の気配を宿すひとつの個人的な神話のトーテムにまとめます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-326"><img src="./assets/roster/326.jpg" alt="XXD Panel 326 · かすれの小さなトーテム・ドライブラシ・酒甕の封紙" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-326"><strong>326</strong> · かすれの小さなトーテム・ドライブラシ・酒甕の封紙</a><br><sub>元の写真を残し、ドライブラシとチョークで作った、控えめで粗削りなトーテムを余白に浮かべます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-327"><img src="./assets/roster/327.jpg" alt="XXD Panel 327 · かすれた小さなシルエット・孔版の重ね刷り・古い貸出カード" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-327"><strong>327</strong> · かすれた小さなシルエット・孔版の重ね刷り・古い貸出カード</a><br><sub>元の写真を残し、主役を古い児童誌から切り取ったような、小さな印刷のしるしに仕上げます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-328"><img src="./assets/roster/328.jpg" alt="XXD Panel 328 · 太字と風景・シルクスクリーンの重ね刷り・旅のステッカー" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-328"><strong>328</strong> · 太字と風景・シルクスクリーンの重ね刷り・旅のステッカー</a><br><sub>元の写真はそのままに、主役をダイカットステッカーのようなレトロなZINEバッジにまとめます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-329"><img src="./assets/roster/329.jpg" alt="XXD Panel 329 · ゆるい細線" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-329"><strong>329</strong> · ゆるい細線</a><br><sub>写真はそのままに、少し揺れる細い線で、静かでゆるい小さなアイコンを描きます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-330"><img src="./assets/roster/330.jpg" alt="XXD Panel 330 · 私だけの宝物" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-330"><strong>330</strong> · 私だけの宝物</a><br><sub>写真はそのままに、手帳の隅に、誰かひとりのものだったような私的な小さな印を残します。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-331"><img src="./assets/roster/331.jpg" alt="XXD Panel 331 · 物語の縁飾り" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-331"><strong>331</strong> · 物語の縁飾り</a><br><sub>写真はそのままに、縁が物語を語り中央は静かに空いた、古い物語の本の一ページに描き直します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-332"><img src="./assets/roster/332.jpg" alt="XXD Panel 332 · 物語の遺し印" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-332"><strong>332</strong> · 物語の遺し印</a><br><sub>写真の主役を、古い物語の本から残されたような小さな印にまとめます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-333"><img src="./assets/roster/333.jpg" alt="XXD Panel 333 · 聖なる技術の遺印" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-333"><strong>333</strong> · 聖なる技術の遺印</a><br><sub>写真の主役を、失われた文明が残したような回路レリーフの小さな印章にまとめます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-334"><img src="./assets/roster/334.jpg" alt="XXD Panel 334 · 神話の蔵書票" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-334"><strong>334</strong> · 神話の蔵書票</a><br><sub>写真の主役を、中央の記号を同じ文様が取り囲む神話的な蔵書票にします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-335"><img src="./assets/roster/335.jpg" alt="XXD Panel 335 · アンダーグラウンド・スタンプ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-335"><strong>335</strong> · アンダーグラウンド・スタンプ</a><br><sub>写真の主役を、ごく小さくしても見分けがつくアンダーグラウンドなストリートバッジにします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-336"><img src="./assets/roster/336.jpg" alt="XXD Panel 336 · 中軸の神印" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-336"><strong>336</strong> · 中軸の神印</a><br><sub>写真を、中軸と入れ子の枠に置かれた静かで神秘的な形而上の小さな印にまとめます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-337"><img src="./assets/roster/337.jpg" alt="XXD Panel 337 · ピクセルの残片" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-337"><strong>337</strong> · ピクセルの残片</a><br><sub>写真の主役を、古いインターネットから掘り出して標本箱に収めたようなローファイなピクセル片にします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-338"><img src="./assets/roster/338.jpg" alt="XXD Panel 338 · ラスターの残紋" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-338"><strong>338</strong> · ラスターの残紋</a><br><sub>写真の主役を、強いシルエットと少ない情報、たった一つの異常点だけのラスター紋章にします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-339"><img src="./assets/roster/339.jpg" alt="XXD Panel 339 · 未来の聖遺物" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-339"><strong>339</strong> · 未来の聖遺物</a><br><sub>写真の気配を、時間にすり減った未来の浅浮き彫りの記念メダルにまとめます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-340"><img src="./assets/roster/340.jpg" alt="XXD Panel 340 · 視覚の特異点" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-340"><strong>340</strong> · 視覚の特異点</a><br><sub>写真を、ほとんどが余白の中に置かれたごく小さな白黒の印にします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-341"><img src="./assets/roster/341.jpg" alt="XXD Panel 341 · 第二の世界" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-341"><strong>341</strong> · 第二の世界</a><br><sub>写真のいちばん気の利いたきっかけが中央線を越え、紙の上で続きを起こします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-342"><img src="./assets/roster/342.jpg" alt="XXD Panel 342 · パンチの余韻" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-342"><strong>342</strong> · パンチの余韻</a><br><sub>一つの型で写真に穴を開け、抜き取った欠片を無地の余白に集め直します。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-343"><img src="./assets/roster/343.jpg" alt="XXD Panel 343 · 浮かぶピクセル画片" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-343"><strong>343</strong> · 浮かぶピクセル画片</a><br><sub>写真の主役を、中央に浮かび右下に柔らかな影を落とす淡いピクセルの小さな絵にします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-344"><img src="./assets/roster/344.jpg" alt="XXD Panel 344 · ミニチュアの台座" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-344"><strong>344</strong> · ミニチュアの台座</a><br><sub>写真の主役を足もとの地面ごと切り出し、角の丸い台座に立つミニチュア模型にします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-345"><img src="./assets/roster/345.jpg" alt="XXD Panel 345 · 暗い地のシルエット" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-345"><strong>345</strong> · 暗い地のシルエット</a><br><sub>写真の主役とそばの数点を平塗りのシルエットにし、暗い地の上にひとかたまりに重ねます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-346"><img src="./assets/roster/346.jpg" alt="XXD Panel 346 · リブガラスの表紙" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-346"><strong>346</strong> · リブガラスの表紙</a><br><sub>写真の主役を、細かな縦リブのガラス越しに撮った雑誌の表紙のような全面クローズアップにします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-347"><img src="./assets/roster/347.jpg" alt="XXD Panel 347 · 衣装の小さな立ち姿" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-347"><strong>347</strong> · 衣装の小さな立ち姿</a><br><sub>写真の主役を正面に立たせて小さな衣装を着せ、旅立つ絵本の登場人物にします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-348"><img src="./assets/roster/348.jpg" alt="XXD Panel 348 · 図鑑の点描" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-348"><strong>348</strong> · 図鑑の点描</a><br><sub>写真の主役を古い博物図鑑に迎え入れ、一色のインクの点だけで標本画にします。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-349"><img src="./assets/roster/349.jpg" alt="XXD Panel 349 · 角片の小島" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-349"><strong>349</strong> · 角片の小島</a><br><sub>写真の主役と足もとの小さな地面を角丸の四角に分け、白地に浮かぶ小島のようにします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-350"><img src="./assets/roster/350.jpg" alt="XXD Panel 350 · ネオンの精霊" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-350"><strong>350</strong> · ネオンの精霊</a><br><sub>写真の一角を淡い線画にし、主役を光る虹色のぽっちゃりした精霊に変えます。</sub></td>
  </tr>
</table>

</details>

<details>
<summary><strong>351–400</strong></summary>

<table>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-351"><img src="./assets/roster/351.jpg" alt="XXD Panel 351 · マーカーの大きな手書き文字" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-351"><strong>351</strong> · マーカーの大きな手書き文字</a><br><sub>写真の隠喩をよれよれのマーカーの大きな文字にし、主役を落書きにして文字の中で遊ばせます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-352"><img src="./assets/roster/352.jpg" alt="XXD Panel 352 · 黒線の小景" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-352"><strong>352</strong> · 黒線の小景</a><br><sub>写真の主役とそばの小物を、大きな雲の下の静かな黒線の小景にします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-353"><img src="./assets/roster/353.jpg" alt="XXD Panel 353 · 点描の光の円錐" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-353"><strong>353</strong> · 点描の光の円錐</a><br><sub>写真の主役を地上の小さな彫線シルエットにし、頭上に巨大な点描の光の円錐を立ちのぼらせます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-354"><img src="./assets/roster/354.jpg" alt="XXD Panel 354 · 太墨の落書き" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-354"><strong>354</strong> · 太墨の落書き</a><br><sub>写真の主役を太い墨線で囲んだずんぐりした簡単な形にし、一本の太い地面線の上に立たせます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-355"><img src="./assets/roster/355.jpg" alt="XXD Panel 355 · 俯瞰の押し文字" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-355"><strong>355</strong> · 俯瞰の押し文字</a><br><sub>主体を真上から見た地面の粒にし、短い一語を溝の大字として横に押します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-356"><img src="./assets/roster/356.jpg" alt="XXD Panel 356 · 地平線からのぞく巨顔" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-356"><strong>356</strong> · 地平線からのぞく巨顔</a><br><sub>写真の主役を地平線の向こうからのぞく巨顔に拡大し、手前には米粒ほどの人だけを残します。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-357"><img src="./assets/roster/357.jpg" alt="XXD Panel 357 · 暗室の一つの光" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-357"><strong>357</strong> · 暗室の一つの光</a><br><sub>写真の主体をごく小さくし、ほぼ真っ黒な画面で唯一の柔らかい光の前に低く置きます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-358"><img src="./assets/roster/358.jpg" alt="XXD Panel 358 · スペクトル記録" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-358"><strong>358</strong> · スペクトル記録</a><br><sub>写真の主役を、暖色の光から冷色へ沈む縦長の霧にし、極細の白い軌道を斜めにかけます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-359"><img src="./assets/roster/359.jpg" alt="XXD Panel 359 · クレヨン小世界" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-359"><strong>359</strong> · クレヨン小世界</a><br><sub>写真の主役を淡いクレヨンの大きなシルエットに収め、中に比率の崩れた小さな世界を描きます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-360"><img src="./assets/roster/360.jpg" alt="XXD Panel 360 · パステルの四角い家" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-360"><strong>360</strong> · パステルの四角い家</a><br><sub>写真の主役をパステルの平塗り色面で組んだ四角い建物に収め、植物を壁から生やします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-361"><img src="./assets/roster/361.jpg" alt="XXD Panel 361 · グラデーション色帯アイコン" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-361"><strong>361</strong> · グラデーション色帯アイコン</a><br><sub>写真の主役を平塗りの小さなアイコンにし、明るい暖色から暗い寒色へ変わる横帯の右上に立たせます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-362"><img src="./assets/roster/362.jpg" alt="XXD Panel 362 · 隅の計器盤" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-362"><strong>362</strong> · 隅の計器盤</a><br><sub>写真でいちばん分かる主体を灰色の線描バッジにし、下の一角から斜めに立ち上がる淡い円盤に載せます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-363"><img src="./assets/roster/363.jpg" alt="XXD Panel 363 · 白紙の線描" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-363"><strong>363</strong> · 白紙の線描</a><br><sub>写真の空間は残し、主役を白い切り紙に替え、太いクレヨンで描き直します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-364"><img src="./assets/roster/364.jpg" alt="XXD Panel 364 · 円点の光柱" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-364"><strong>364</strong> · 円点の光柱</a><br><sub>写真の主体を大きさの違う円点にまとめ、細い蛍光の光の柱で点の格子に固定します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-365"><img src="./assets/roster/365.jpg" alt="XXD Panel 365 · 鉛筆枠の詩ページ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-365"><strong>365</strong> · 鉛筆枠の詩ページ</a><br><sub>写真を縦枠に切り抜き、角から伸びる鉛筆線と手書き注釈で暖白の詩ページにします。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-366"><img src="./assets/roster/366.jpg" alt="XXD Panel 366 · 縦列の点彩" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-366"><strong>366</strong> · 縦列の点彩</a><br><sub>写真の主体を縦に並ぶ涼やかな点彩の大形にまとめ、暖かい縦線と縞模様の大文字を添えます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-367"><img src="./assets/roster/367.jpg" alt="XXD Panel 367 · 枠を貫く細線と詩" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-367"><strong>367</strong> · 枠を貫く細線と詩</a><br><sub>写真を冷たい色調の接写枠に収め、枠を越える一本の細線と縦書きの題・短詩を配します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-368"><img src="./assets/roster/368.jpg" alt="XXD Panel 368 · 文字の光錐" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-368"><strong>368</strong> · 文字の光錐</a><br><sub>写真の主体を暗い地の底に小さなシルエットとして沈め、行ごとに広がる同色の文字で一筋の光の円錐を組みます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-369"><img src="./assets/roster/369.jpg" alt="XXD Panel 369 · ずらし描線の写真切り抜き" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-369"><strong>369</strong> · ずらし描線の写真切り抜き</a><br><sub>主役を写真のまま切り抜き、誇張した仕草と意外な小道具を乾いたずらし線で浅い地に浮かべます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-370"><img src="./assets/roster/370.jpg" alt="XXD Panel 370 · 厚塗り二色面" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-370"><strong>370</strong> · 厚塗り二色面</a><br><sub>写真の主色と副色、空間の流れを抜き出し、ナイフの厚塗りと櫛状のドライブラシで境界をぼかした上下の二色面に描きます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-371"><img src="./assets/roster/371.jpg" alt="XXD Panel 371 · 切り抜き線画の小人" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-371"><strong>371</strong> · 切り抜き線画の小人</a><br><sub>写真の主役を冷たい白地へ切り抜き、指先ほどの黒線小人が縁で働く遊び絵にします。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-372"><img src="./assets/roster/372.jpg" alt="XXD Panel 372 · ふるえ筆の地平線" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-372"><strong>372</strong> · ふるえ筆の地平線</a><br><sub>写真の主体を、ふるえ筆の単線と淡い暖色で起伏する地平線上の素朴な小さな形に描きます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-373"><img src="./assets/roster/373.jpg" alt="XXD Panel 373 · 色面の白抜きシルエット" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-373"><strong>373</strong> · 色面の白抜きシルエット</a><br><sub>写真の象徴的な物を輪郭線のない白抜きシルエットに分解し、鮮やかな単色の色面に散らします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-374"><img src="./assets/roster/374.jpg" alt="XXD Panel 374 · スターバースト切り抜き" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-374"><strong>374</strong> · スターバースト切り抜き</a><br><sub>写真の主体を精密に切り抜いて暖かなクリーム地に平貼りし、ギザギザの星とマーカー文字にぶつけます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-375"><img src="./assets/roster/375.jpg" alt="XXD Panel 375 · 白縁ステッカー注釈" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-375"><strong>375</strong> · 白縁ステッカー注釈</a><br><sub>主役と身近な場面を白縁の切り抜きステッカーにし、暖白地にマーカー文字と対称の矢印注釈を添えます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-376"><img src="./assets/roster/376.jpg" alt="XXD Panel 376 · 原色の切り絵文字" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-376"><strong>376</strong> · 原色の切り絵文字</a><br><sub>写真の主体を鮮やかな単色の切り絵にまとめ、弾む原色の手切り文字を縫うように組みます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-377"><img src="./assets/roster/377.jpg" alt="XXD Panel 377 · 色帯の半身らくがき" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-377"><strong>377</strong> · 色帯の半身らくがき</a><br><sub>写真の人物や物をゆかいな小キャラクターに擬人化し、下端の鮮やかな色帯から上半身だけのぞかせます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-378"><img src="./assets/roster/378.jpg" alt="XXD Panel 378 · 大文字に絡む落書き" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-378"><strong>378</strong> · 大文字に絡む落書き</a><br><sub>写真の動きを丸太い特色の話し言葉にし、揺れる線の落書きを字の前後へ絡ませて描きます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-379"><img src="./assets/roster/379.jpg" alt="XXD Panel 379 · かすれ色面の線画" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-379"><strong>379</strong> · かすれ色面の線画</a><br><sub>写真の主役を均等な黒線で描き、かすれ縁の鮮やかな色面に浮かべて手書きの大字と対話を添えます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-380"><img src="./assets/roster/380.jpg" alt="XXD Panel 380 · 横縞クレヨン手帳" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-380"><strong>380</strong> · 横縞クレヨン手帳</a><br><sub>写真の主体と小物をクレヨン画にまとめ、淡い横縞の矩形からはみ出す手帳風に仕立てます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-381"><img src="./assets/roster/381.jpg" alt="XXD Panel 381 · 手ぶれ線の四コマ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-381"><strong>381</strong> · 手ぶれ線の四コマ</a><br><sub>上に写真を残し、下に震える黒線で日常の四コマを描きます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-382"><img src="./assets/roster/382.jpg" alt="XXD Panel 382 · 三コマ風刺譚" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-382"><strong>382</strong> · 三コマ風刺譚</a><br><sub>写真を上に残し、主体と動きを下の三コマ漫画に描き直します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-383"><img src="./assets/roster/383.jpg" alt="XXD Panel 383 · ペン線リレー" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-383"><strong>383</strong> · ペン線リレー</a><br><sub>写真の主役と動きを、白黒の線描キャラクターがつなぐ小さな芝居にします。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-384"><img src="./assets/roster/384.jpg" alt="XXD Panel 384 · 横縞のぞき窓" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-384"><strong>384</strong> · 横縞のぞき窓</a><br><sub>上半分は写真のまま、下半分は単色の横縞の隙間から主体をのぞかせます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-385"><img src="./assets/roster/385.jpg" alt="XXD Panel 385 · ゆる線の会話漫画" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-385"><strong>385</strong> · ゆる線の会話漫画</a><br><sub>写真の主役を、波打つ地平線に並ぶ簡単なキャラクターに描き替えます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-386"><img src="./assets/roster/386.jpg" alt="XXD Panel 386 · 白抜き九コマ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-386"><strong>386</strong> · 白抜き九コマ</a><br><sub>写真の主役を白黒の白抜きキャラクターにし、九つのコマで少しずつ変化させます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-387"><img src="./assets/roster/387.jpg" alt="XXD Panel 387 · 行進らくがき" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-387"><strong>387</strong> · 行進らくがき</a><br><sub>写真の主役を、横向きに行進する素朴な小さなキャラクターに描き替えます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-388"><img src="./assets/roster/388.jpg" alt="XXD Panel 388 · 窓枠の民芸紋章" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-388"><strong>388</strong> · 窓枠の民芸紋章</a><br><sub>写真の空間と主役を、温もりのある民芸風の紋章にまとめます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-389"><img src="./assets/roster/389.jpg" alt="XXD Panel 389 · 心の声の落書き枠" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-389"><strong>389</strong> · 心の声の落書き枠</a><br><sub>写真の一場面を、大きな心の声と小さな人物の返事で漫画にします。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-390"><img src="./assets/roster/390.jpg" alt="XXD Panel 390 · クレヨンの不機嫌絵" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-390"><strong>390</strong> · クレヨンの不機嫌絵</a><br><sub>写真を上に残し、主体と小道具を不機嫌な落書きにします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-391"><img src="./assets/roster/391.jpg" alt="XXD Panel 391 · 三つの描き分けアイコン" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-391"><strong>391</strong> · 三つの描き分けアイコン</a><br><sub>写真の主体を、描き方の異なる三つの単色アイコンにまとめます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-392"><img src="./assets/roster/392.jpg" alt="XXD Panel 392 · テープ留めコラージュ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-392"><strong>392</strong> · テープ留めコラージュ</a><br><sub>写真の主体を切り抜き、斜めの銀灰色テープで壁に留めます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-393"><img src="./assets/roster/393.jpg" alt="XXD Panel 393 · 奥行き時計画面" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-393"><strong>393</strong> · 奥行き時計画面</a><br><sub>写真の主体を横に広げ、白地の大きな淡色時刻に重ねます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-394"><img src="./assets/roster/394.jpg" alt="XXD Panel 394 · 寝そべり手描きドゥードゥル" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-394"><strong>394</strong> · 寝そべり手描きドゥードゥル</a><br><sub>写真の主体を、くつろいで寝そべる落書きにし、小さな手書きのひと言を添えます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-395"><img src="./assets/roster/395.jpg" alt="XXD Panel 395 · 墨だまり三つ子" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-395"><strong>395</strong> · 墨だまり三つ子</a><br><sub>写真の主役を、黒い太ペンで描く三つのむすっとしたミニキャラにします。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-396"><img src="./assets/roster/396.jpg" alt="XXD Panel 396 · クレヨン日記" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-396"><strong>396</strong> · クレヨン日記</a><br><sub>上には写真を残し、下には主役を幼いクレヨン日記の絵として描きます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-397"><img src="./assets/roster/397.jpg" alt="XXD Panel 397 · 白影の別れ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-397"><strong>397</strong> · 白影の別れ</a><br><sub>写真を冷たい灰色の映画スチルにし、ひとつの主体を光る白い不在として浮かび上がらせます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-398"><img src="./assets/roster/398.jpg" alt="XXD Panel 398 · ゆるいクレヨン劇" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-398"><strong>398</strong> · ゆるいクレヨン劇</a><br><sub>写真を上に残し、下には主体をクレヨンの小さな劇として描きます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-399"><img src="./assets/roster/399.jpg" alt="XXD Panel 399 · ゆれる墨線絵本" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-399"><strong>399</strong> · ゆれる墨線絵本</a><br><sub>上には写真を残し、下には揺れる墨線と一色の差し色で描き直します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-400"><img src="./assets/roster/400.jpg" alt="XXD Panel 400 · 刻み字の格子" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-400"><strong>400</strong> · 刻み字の格子</a><br><sub>写真の主役を単色のシルエットにし、縦組みの大きな文字と罫線の格子に収めます。</sub></td>
  </tr>
</table>

</details>

<details>
<summary><strong>401–450</strong></summary>

<table>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-401"><img src="./assets/roster/401.jpg" alt="XXD Panel 401 · 駅名板の線画" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-401"><strong>401</strong> · 駅名板の線画</a><br><sub>写真を単色の線画旅行ポスターにまとめ、駅名板のような大見出しを添えます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-402"><img src="./assets/roster/402.jpg" alt="XXD Panel 402 · 白線の測量図" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-402"><strong>402</strong> · 白線の測量図</a><br><sub>写真の主体を、黒地に白線で描く測量図へと置き換えます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-403"><img src="./assets/roster/403.jpg" alt="XXD Panel 403 · レトロ工場ラベル文字" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-403"><strong>403</strong> · レトロ工場ラベル文字</a><br><sub>写真の主体を枠からはみ出す平塗りの大きな形にまとめ、対称の工場ラベル文字で囲みます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-404"><img src="./assets/roster/404.jpg" alt="XXD Panel 404 · ポップ文字ブロック" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-404"><strong>404</strong> · ポップ文字ブロック</a><br><sub>写真の主役を幾何学的な大きな形にまとめ、鮮やかな対比色の文字ブロックで輪郭を組み立てます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-405"><img src="./assets/roster/405.jpg" alt="XXD Panel 405 · 墨線ずらしの色面" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-405"><strong>405</strong> · 墨線ずらしの色面</a><br><sub>写真の主役を大きく面取りした原色の多角形にまとめ、ずれた太い墨線と遊び心ある文字組みに仕上げます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-406"><img src="./assets/roster/406.jpg" alt="XXD Panel 406 · 二進数字の色格子" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-406"><strong>406</strong> · 二進数字の色格子</a><br><sub>写真の主体を冷たい淡灰白の地に、等幅の数字と鮮やかな色マスで組んだピクセルポップ画に変えます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-407"><img src="./assets/roster/407.jpg" alt="XXD Panel 407 · ピクセル道案内" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-407"><strong>407</strong> · ピクセル道案内</a><br><sub>上半分に写真を残し、下半分を明るいピクセルの色面と黒い案内ラベルにします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-408"><img src="./assets/roster/408.jpg" alt="XXD Panel 408 · 真っ黒シルエット・1ビットドット絵・ソフトの外箱" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-408"><strong>408</strong> · 真っ黒シルエット・1ビットドット絵・ソフトの外箱</a><br><sub>上半分は写真を残し、下半分は主役を白黒ビットマップのシルエットと放射状の破片に変えます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-409"><img src="./assets/roster/409.jpg" alt="XXD Panel 409 · ゆるい太線ドゥードル" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-409"><strong>409</strong> · ゆるい太線ドゥードル</a><br><sub>写真を上に残し、下半分の主体を暖色の太線イラストに描き直します。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-410"><img src="./assets/roster/410.jpg" alt="XXD Panel 410 · とぼけ顔の行列" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-410"><strong>410</strong> · とぼけ顔の行列</a><br><sub>写真の主役や小物を、とぼけた顔のキャラクターにして横一列に並べます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-411"><img src="./assets/roster/411.jpg" alt="XXD Panel 411 · ゆる筆のひとりごと" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-411"><strong>411</strong> · ゆる筆のひとりごと</a><br><sub>写真の主役をゆるいマーカーの落書きにし、ひねりのある心の声を添えます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-412"><img src="./assets/roster/412.jpg" alt="XXD Panel 412 · 明線の案内図" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-412"><strong>412</strong> · 明線の案内図</a><br><sub>写真の主体を丸みのある黒線画にし、太い題字と案内ラベルを添えます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-413"><img src="./assets/roster/413.jpg" alt="XXD Panel 413 · ゆる顔タイプ札" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-413"><strong>413</strong> · ゆる顔タイプ札</a><br><sub>写真の主体と動きを、ユーモラスなタイプカードのキャラクターに描きます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-414"><img src="./assets/roster/414.jpg" alt="XXD Panel 414 · 線描日記" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-414"><strong>414</strong> · 線描日記</a><br><sub>上には写真を残し、下には主体と動作を白黒の絵日記として描きます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-415"><img src="./assets/roster/415.jpg" alt="XXD Panel 415 · 斜め帯の小景" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-415"><strong>415</strong> · 斜め帯の小景</a><br><sub>上部に写真を残し、下部では主体をずらした斜めの三つの帯で描き直します。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-416"><img src="./assets/roster/416.jpg" alt="XXD Panel 416 · 鏡映ツーシーン漫画" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-416"><strong>416</strong> · 鏡映ツーシーン漫画</a><br><sub>写真の主体を、状態が反転する温かなちびキャラ漫画にします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-417"><img src="./assets/roster/417.jpg" alt="XXD Panel 417 · 彫りの対の静物" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-417"><strong>417</strong> · 彫りの対の静物</a><br><sub>写真の主題を、断面と丸ごとの実物を並べた静物に置き換えます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-418"><img src="./assets/roster/418.jpg" alt="XXD Panel 418 · 静かな空押し" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-418"><strong>418</strong> · 静かな空押し</a><br><sub>写真の主体を、淡い色の空押しによる幾何学的な図形にまとめます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-419"><img src="./assets/roster/419.jpg" alt="XXD Panel 419 · 暖色タイポ旅ポスター" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-419"><strong>419</strong> · 暖色タイポ旅ポスター</a><br><sub>遠景を大きな縦長文字に映し、主体が文字に重なる旅の編集ポスターにします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-420"><img src="./assets/roster/420.jpg" alt="XXD Panel 420 · 二色弧線ポスター" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-420"><strong>420</strong> · 二色弧線ポスター</a><br><sub>写真の主体をパステル調の二色面に重ね、大きな文字と筆記体の弧線で囲みます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-421"><img src="./assets/roster/421.jpg" alt="XXD Panel 421 · 透けるリボンの螺旋" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-421"><strong>421</strong> · 透けるリボンの螺旋</a><br><sub>写真の主題を、光を通すリボンが軸のまわりを巡る立体に描き直します。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-422"><img src="./assets/roster/422.jpg" alt="XXD Panel 422 · ゆら線の白い群像" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-422"><strong>422</strong> · ゆら線の白い群像</a><br><sub>写真の人物や物を、不規則な白い形を囲むとぼけた漫画の仲間たちにします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-423"><img src="./assets/roster/423.jpg" alt="XXD Panel 423 · 白地の円線画" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-423"><strong>423</strong> · 白地の円線画</a><br><sub>上部に写真を残し、下部では主体を切り取り、円と細い落書き線で組み立てます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-424"><img src="./assets/roster/424.jpg" alt="XXD Panel 424 · 淡霧の窓" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-424"><strong>424</strong> · 淡霧の窓</a><br><sub>写真の主役を淡い単色の窓に浮かべ、軽やかな軌道線を重ねます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-425"><img src="./assets/roster/425.jpg" alt="XXD Panel 425 · 拓染の小景" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-425"><strong>425</strong> · 拓染の小景</a><br><sub>写真の質感を斜めに広がる拓染風の色面にし、暖かな紙色に小さな景を添えます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-426"><img src="./assets/roster/426.jpg" alt="XXD Panel 426 · クレヨンのひとこと" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-426"><strong>426</strong> · クレヨンのひとこと</a><br><sub>写真を上に残し、下には主体を揺れるクレヨン線で描き、一か所だけ鮮やかに彩ります。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-427"><img src="./assets/roster/427.jpg" alt="XXD Panel 427 · 表面の中景" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-427"><strong>427</strong> · 表面の中景</a><br><sub>主体の表面を拡大した背景に、全体の切り抜きを中央に重ねます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-428"><img src="./assets/roster/428.jpg" alt="XXD Panel 428 · 二色の記念印" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-428"><strong>428</strong> · 二色の記念印</a><br><sub>写真の主体を暖かな灰白の方形印にまとめ、冷色は文字と線、暖色は主体に使います。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-429"><img src="./assets/roster/429.jpg" alt="XXD Panel 429 · 木版の半券" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-429"><strong>429</strong> · 木版の半券</a><br><sub>写真の主体を白黒の木版に刻み、ミシン目の白い半券にして黒地に浮かせます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-430"><img src="./assets/roster/430.jpg" alt="XXD Panel 430 · 墨筆の黄暦" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-430"><strong>430</strong> · 墨筆の黄暦</a><br><sub>写真の上半分を残し、下を白地の墨筆黄暦にして、主体を墨の影にまとめます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-431"><img src="./assets/roster/431.jpg" alt="XXD Panel 431 · 色地の白カード" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-431"><strong>431</strong> · 色地の白カード</a><br><sub>写真の主体を二色の平塗りにし、鮮やかな色地に浮く白いカードへまとめます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-432"><img src="./assets/roster/432.jpg" alt="XXD Panel 432 · 粘土の起動画面" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-432"><strong>432</strong> · 粘土の起動画面</a><br><sub>写真の下半分を光沢のある粘土の記号にし、ドット文字と斜めの文字帯を添えます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-433"><img src="./assets/roster/433.jpg" alt="XXD Panel 433 · 線刻の角印" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-433"><strong>433</strong> · 線刻の角印</a><br><sub>写真の主体を角印の幾何紋にまとめ、太い陽刻線を別の色の点描の上に重ねます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-434"><img src="./assets/roster/434.jpg" alt="XXD Panel 434 · 目打ち淡彩" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-434"><strong>434</strong> · 目打ち淡彩</a><br><sub>写真の場面を淡い水彩の目打ち切手に収め、月の消印と短い注を添えます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-435"><img src="./assets/roster/435.jpg" alt="XXD Panel 435 · 淡い格子のシルエット" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-435"><strong>435</strong> · 淡い格子のシルエット</a><br><sub>上半分に写真を残し、下半分では被写体を同色の淡い格子の上の塗りつぶしの影にします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-436"><img src="./assets/roster/436.jpg" alt="XXD Panel 436 · カプセルのラベル" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-436"><strong>436</strong> · カプセルのラベル</a><br><sub>上半分は写真のまま、下半分は冷たい白地の方眼に、物を平たいシールとカプセルの色帯へ収めます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-437"><img src="./assets/roster/437.jpg" alt="XXD Panel 437 · 中抜きの単線" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-437"><strong>437</strong> · 中抜きの単線</a><br><sub>上半分は写真のまま、下半分は純白の地に浮かぶ中抜きの単線と、重ねた心の声になります。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-438"><img src="./assets/roster/438.jpg" alt="XXD Panel 438 · 群青の空線" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-438"><strong>438</strong> · 群青の空線</a><br><sub>写真の主体と隣の一つを、群青一色の開いた線描にし、小さなゲーム画面のような短いセリフを添えます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-439"><img src="./assets/roster/439.jpg" alt="XXD Panel 439 · 地平線の問答" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-439"><strong>439</strong> · 地平線の問答</a><br><sub>写真の人や物を話せる簡筆にし、波打つ地平線の上で問いと答えにします。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-440"><img src="./assets/roster/440.jpg" alt="XXD Panel 440 · はさみ切りシール" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-440"><strong>440</strong> · はさみ切りシール</a><br><sub>写真の物と動作と場面を、白い地の上の素朴なシールの小さな塊にします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-441"><img src="./assets/roster/441.jpg" alt="XXD Panel 441 · 点目の色帯" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-441"><strong>441</strong> · 点目の色帯</a><br><sub>写真の主体と典型的な物を、丸い点目のキャラクターにして、色帯から上半身だけ出します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-442"><img src="./assets/roster/442.jpg" alt="XXD Panel 442 · 白黒同心円・クレイレンダー・現代彫刻の展示台" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-442"><strong>442</strong> · 白黒同心円・クレイレンダー・現代彫刻の展示台</a><br><sub>写真の被写体をマットな無彩色の小さな像に縮小し、淡いウォームグレーを背景にして、白黒同心円の中央に立たせます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-443"><img src="./assets/roster/443.jpg" alt="XXD Panel 443 · 円盤のシルエット" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-443"><strong>443</strong> · 円盤のシルエット</a><br><sub>写真の主体を単色のシルエットに切り、暖かな白地の硬い円盤へ斜めに重ねます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-444"><img src="./assets/roster/444.jpg" alt="XXD Panel 444 · アーチ窓の白軌道" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-444"><strong>444</strong> · アーチ窓の白軌道</a><br><sub>写真でいちばん気配の強い断片を近黒のアーチ窓に切り取り、細い白い軌道を斜めに通します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-445"><img src="./assets/roster/445.jpg" alt="XXD Panel 445 · 朱の巨大数字" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-445"><strong>445</strong> · 朱の巨大数字</a><br><sub>上に写真を残し、下を白い地の朱色日めくりにして、左に巨大な数字を置きます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-446"><img src="./assets/roster/446.jpg" alt="XXD Panel 446 · 枠の名簿" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-446"><strong>446</strong> · 枠の名簿</a><br><sub>写真の物を同じ大きさの単色線描の枠に分け、名札のような縦書きを添えます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-447"><img src="./assets/roster/447.jpg" alt="XXD Panel 447 · 輪字の破枠" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-447"><strong>447</strong> · 輪字の破枠</a><br><sub>写真を中央の小さな白黒に切り、クリーム色の輪書きが枠を破って横切ります。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-448"><img src="./assets/roster/448.jpg" alt="XXD Panel 448 · 暖白の二色格子" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-448"><strong>448</strong> · 暖白の二色格子</a><br><sub>写真を暖白の地の二色小画面に分け、塗りと余白を市松に並べます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-449"><img src="./assets/roster/449.jpg" alt="XXD Panel 449 · 中空の震え線" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-449"><strong>449</strong> · 中空の震え線</a><br><sub>写真の主体を、中の空いた震える線にまとめ、下に記録カードの短い語と番号を置きます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-450"><img src="./assets/roster/450.jpg" alt="XXD Panel 450 · 蛍光ドット文字" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-450"><strong>450</strong> · 蛍光ドット文字</a><br><sub>写真の主体を単一の蛍光暖色で切り抜き、冷たい灰地の黒いドット文字に絡めます。</sub></td>
  </tr>
</table>

</details>

<details>
<summary><strong>451–500</strong></summary>

<table>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-451"><img src="./assets/roster/451.jpg" alt="XXD Panel 451 · 等角断面" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-451"><strong>451</strong> · 等角断面</a><br><sub>写真の主体を単色の等角線画にまとめ、左端の色帯と仕様表で釣り合わせます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-452"><img src="./assets/roster/452.jpg" alt="XXD Panel 452 · カラー縞3連タグ・ネガポジ反転・古い商品の側面ラベル" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-452"><strong>452</strong> · カラー縞3連タグ・ネガポジ反転・古い商品の側面ラベル</a><br><sub>写真を斜投影の縞模様のアイコンにして温かみのある白地に収め、真ん中の1点だけネガポジ反転させます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-453"><img src="./assets/roster/453.jpg" alt="XXD Panel 453 · 六コマ溶解" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-453"><strong>453</strong> · 六コマ溶解</a><br><sub>写真の主体を単色の横帯に白抜きのシルエットで収め、コマごとに崩して幾何の面へ溶かします。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-454"><img src="./assets/roster/454.jpg" alt="XXD Panel 454 · 点線の象形" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-454"><strong>454</strong> · 点線の象形</a><br><sub>写真の主体と動作と物を一色の象形にまとめ、点線の折れ線でつなぎます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-455"><img src="./assets/roster/455.jpg" alt="XXD Panel 455 · 市松の画素" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-455"><strong>455</strong> · 市松の画素</a><br><sub>写真の主体を冷たい白地の初期パソコン画素にまとめ、中軸へ整った格子の塊を置きます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-456"><img src="./assets/roster/456.jpg" alt="XXD Panel 456 · 白い剪影色面" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-456"><strong>456</strong> · 白い剪影色面</a><br><sub>写真の主体を純白の負形にし、暖色の幾何色面で雑誌の表紙のように組みます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-457"><img src="./assets/roster/457.jpg" alt="XXD Panel 457 · 仕切り断面" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-457"><strong>457</strong> · 仕切り断面</a><br><sub>主体と典型的な物を対称の白い形にまとめ、一色の色面で仕切ります。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-458"><img src="./assets/roster/458.jpg" alt="XXD Panel 458 · 蛍光斜線" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-458"><strong>458</strong> · 蛍光斜線</a><br><sub>写真の主体を直線と円と半円弧にまとめ、蛍光の斜線で織った色面の上に置きます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-459"><img src="./assets/roster/459.jpg" alt="XXD Panel 459 · ベージュ横帯" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-459"><strong>459</strong> · ベージュ横帯</a><br><sub>写真の主体と空間を、暖かいベージュ地の硬いかど色帯にまとめます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-460"><img src="./assets/roster/460.jpg" alt="XXD Panel 460 · 淡彩案内図" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-460"><strong>460</strong> · 淡彩案内図</a><br><sub>写真の上半分を残し、下半分を淡彩の平塗り線描で案内図にします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-461"><img src="./assets/roster/461.jpg" alt="XXD Panel 461 · 断面の小部屋" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-461"><strong>461</strong> · 断面の小部屋</a><br><sub>写真を上に残し、下を高低の小部屋に切って、店先の題字を台座にします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-462"><img src="./assets/roster/462.jpg" alt="XXD Panel 462 · 透かし線網" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-462"><strong>462</strong> · 透かし線網</a><br><sub>写真の主体を板と細い棒にまとめ、色の線網を透かして太い黒の地平線の上に立たせます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-463"><img src="./assets/roster/463.jpg" alt="XXD Panel 463 · 暖灰の負形" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-463"><strong>463</strong> · 暖灰の負形</a><br><sub>写真の主体を暖かい灰の地の上の単色幾何のかけらにまとめ、地の色で体積を補います。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-464"><img src="./assets/roster/464.jpg" alt="XXD Panel 464 · 線網の黒影" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-464"><strong>464</strong> · 線網の黒影</a><br><sub>写真の主体を濃い黒のシルエットに収め、周りの物を細い線と節点の網にほどきます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-465"><img src="./assets/roster/465.jpg" alt="XXD Panel 465 · コバルト立面" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-465"><strong>465</strong> · コバルト立面</a><br><sub>写真を目線の正面小景にまとめ、鮮やかなコバルトブルーの均一な線だけで描きます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-466"><img src="./assets/roster/466.jpg" alt="XXD Panel 466 · 軸測の小間" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-466"><strong>466</strong> · 軸測の小間</a><br><sub>写真の空間を上から切り開き、暖かな灰ベージュの地に等軸測の白描で置きます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-467"><img src="./assets/roster/467.jpg" alt="XXD Panel 467 · 単色の立面" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-467"><strong>467</strong> · 単色の立面</a><br><sub>写真を暖灰の地の単色正面線描にまとめ、題字を物の上に繰り返します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-468"><img src="./assets/roster/468.jpg" alt="XXD Panel 468 · 陰刻の点版" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-468"><strong>468</strong> · 陰刻の点版</a><br><sub>写真の主体を、暖かい生成り地の単色の幾何にまとめ、白抜きの線と点で刻みます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-469"><img src="./assets/roster/469.jpg" alt="XXD Panel 469 · 一本線の三景" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-469"><strong>469</strong> · 一本線の三景</a><br><sub>写真を、一本の地平線に並ぶ三つの単色線画にし、下に太い丸字を置きます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-470"><img src="./assets/roster/470.jpg" alt="XXD Panel 470 · 朱線スケッチ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-470"><strong>470</strong> · 朱線スケッチ</a><br><sub>下半分を、暖かなベージュ地の小さな朱色の線描にします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-471"><img src="./assets/roster/471.jpg" alt="XXD Panel 471 · ずれ段の等角" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-471"><strong>471</strong> · ずれ段の等角</a><br><sub>写真の上半分を残し、下半分を暖白地の単色等角のずれ段に描き換えます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-472"><img src="./assets/roster/472.jpg" alt="XXD Panel 472 · 冷白の重ね線" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-472"><strong>472</strong> · 冷白の重ね線</a><br><sub>写真を冷たい白地の等幅単色線画にまとめ、明るい都市の全景へ重ねます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-473"><img src="./assets/roster/473.jpg" alt="XXD Panel 473 · 白抜きの彩り模様" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-473"><strong>473</strong> · 白抜きの彩り模様</a><br><sub>写真の主体を白抜きのすき間で分けた鮮やかな幾何学模様に組み替え、純白の地に敷き詰めます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-474"><img src="./assets/roster/474.jpg" alt="XXD Panel 474 · 色面のアーチ区画" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-474"><strong>474</strong> · 色面のアーチ区画</a><br><sub>写真の主体と物を重なるアーチ区画に収め、輪郭のない鮮やかな平塗りで描きます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-475"><img src="./assets/roster/475.jpg" alt="XXD Panel 475 · 暖白の切り影" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-475"><strong>475</strong> · 暖白の切り影</a><br><sub>写真の主体と光影を、暖白の地の単色な影の切面にまとめ、光は余白に溶かします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-476"><img src="./assets/roster/476.jpg" alt="XXD Panel 476 · アーチ手書き文字・版ズレのベタ塗り・丸い手鏡の裏" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-476"><strong>476</strong> · アーチ手書き文字・版ズレのベタ塗り・丸い手鏡の裏</a><br><sub>写真の主役を震える黒の線画にまとめ、純白の背景に収めて版ズレの淡彩を効かせ、上に短い手帳風タイトルをアーチ状に添えます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-477"><img src="./assets/roster/477.jpg" alt="XXD Panel 477 · ループ線のコマ図" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-477"><strong>477</strong> · ループ線のコマ図</a><br><sub>写真の要素を暖白地の角丸コマにまとめ、一本のループ線でつなぎ、下にチェック表を添えます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-478"><img src="./assets/roster/478.jpg" alt="XXD Panel 478 · 平筆の格子紋" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-478"><strong>478</strong> · 平筆の格子紋</a><br><sub>写真の主体と動きを単色の平筆フォルムにまとめ、淡く暖かい地の細線格子に組み込みます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-479"><img src="./assets/roster/479.jpg" alt="XXD Panel 479 · 製図線と色面" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-479"><strong>479</strong> · 製図線と色面</a><br><sub>写真の主体を暖かい白地の鮮やかな色面にまとめ、斜線帯とアンカー枠、角度弧で切り分けます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-480"><img src="./assets/roster/480.jpg" alt="XXD Panel 480 · 幾何切り貼りの頁" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-480"><strong>480</strong> · 幾何切り貼りの頁</a><br><sub>写真の主体を暖かな白地の輪郭ない幾何の切り貼りにまとめ、書物の頁のように余白と文字を組みます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-481"><img src="./assets/roster/481.jpg" alt="XXD Panel 481 · 多面スライス" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-481"><strong>481</strong> · 多面スライス</a><br><sub>写真を純白の地に浮かぶ多面の軸測スライスにまとめ、左上に細い題字枠を添えます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-482"><img src="./assets/roster/482.jpg" alt="XXD Panel 482 · 色面の図と地" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-482"><strong>482</strong> · 色面の図と地</a><br><sub>写真の主体を鮮やかな純色面の平塗りシルエットにまとめ、明るい負空間を底帯まで縦に切り出します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-483"><img src="./assets/roster/483.jpg" alt="XXD Panel 483 · 白スリットの黒ブロック" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-483"><strong>483</strong> · 白スリットの黒ブロック</a><br><sub>写真の主体を純白地上の斜軸測の黒ブロックにまとめ、白い切れ目で立体を起こし一色で照らします。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-484"><img src="./assets/roster/484.jpg" alt="XXD Panel 484 · 色重ねのブロック" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-484"><strong>484</strong> · 色重ねのブロック</a><br><sub>写真の主体と物を純白の地のバウハウス幾何ブロックに組み、重なりで色を替えます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-485"><img src="./assets/roster/485.jpg" alt="XXD Panel 485 · 斜め二色の点彩" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-485"><strong>485</strong> · 斜め二色の点彩</a><br><sub>写真の主体を極細の墨線にまとめ、斜め二色の鮮やかな地と点彩の消え際へ置きます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-486"><img src="./assets/roster/486.jpg" alt="XXD Panel 486 · ずらし色面の太線画" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-486"><strong>486</strong> · ずらし色面の太線画</a><br><sub>写真の主体を純白の地に太い黒線で描き、ずれた角張る色面と小さな記号を添えます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-487"><img src="./assets/roster/487.jpg" alt="XXD Panel 487 · 波打つ重ね円" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-487"><strong>487</strong> · 波打つ重ね円</a><br><sub>写真の主体とリズムを、純白地に鮮やかな重ね円の波と点、放射の光芒へ組み替えます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-488"><img src="./assets/roster/488.jpg" alt="XXD Panel 488 · 白抜き木版" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-488"><strong>488</strong> · 白抜き木版</a><br><sub>写真を暖かな白地のわずかに傾いた単色版に収め、陰刻の白抜きと乾いた刷り味で北欧木版にします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-489"><img src="./assets/roster/489.jpg" alt="XXD Panel 489 · 二色の断面" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-489"><strong>489</strong> · 二色の断面</a><br><sub>写真の主体を鮮やかな単色地の純白の大形と台形台座にまとめ、極細の単線で区切ります。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-490"><img src="./assets/roster/490.jpg" alt="XXD Panel 490 · 枠越え平塗りチケット" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-490"><strong>490</strong> · 枠越え平塗りチケット</a><br><sub>写真の主体を丸みのある平塗りにまとめ、彩色の地に浮かぶ丸角チケットの窓から枠を越えて覗かせます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-491"><img src="./assets/roster/491.jpg" alt="XXD Panel 491 · かすれ縁のオイルパステル" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-491"><strong>491</strong> · かすれ縁のオイルパステル</a><br><sub>主体を豆粒目のかすれ縁オイルパステル画にし、斜めの面の奥から枠外へのぞかせます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-492"><img src="./assets/roster/492.jpg" alt="XXD Panel 492 · 色地の平塗り絵本" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-492"><strong>492</strong> · 色地の平塗り絵本</a><br><sub>写真の主体と小物を鮮やかな色地の上の輪郭のない平塗り絵にまとめ、同色の楕円影に寄せます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-493"><img src="./assets/roster/493.jpg" alt="XXD Panel 493 · 大きなパステルの囲み" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-493"><strong>493</strong> · 大きなパステルの囲み</a><br><sub>写真の景物をクリーム地の柔らかなパステルに描き直し、巨大な形が小さな中心を包みます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-494"><img src="./assets/roster/494.jpg" alt="XXD Panel 494 · ぼかしと円弧の図解" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-494"><strong>494</strong> · ぼかしと円弧の図解</a><br><sub>写真の主体を淡いパステルの霧影にぼかし、極細の濃墨円弧と破線でスイス風の図解に組みます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-495"><img src="./assets/roster/495.jpg" alt="XXD Panel 495 · 単色マーカー落書き" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-495"><strong>495</strong> · 単色マーカー落書き</a><br><sub>写真の主役を白地に鮮やかな単色マーカーの走り描きにし、周りに同筆の心の声を散らします。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-496"><img src="./assets/roster/496.jpg" alt="XXD Panel 496 · 枠を越える単線" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-496"><strong>496</strong> · 枠を越える単線</a><br><sub>写真を真っ白な地の極簡な輪郭と平塗りにまとめ、細い黒枠から飛び出す鮮やかな単線で小さな主体をつなぎます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-497"><img src="./assets/roster/497.jpg" alt="XXD Panel 497 · 単彩の墨線画" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-497"><strong>497</strong> · 単彩の墨線画</a><br><sub>写真の主体と小物を純白の地に揺れる墨線と単彩の平塗り、要所の黒で描き、上に同じペンのひと言を浮かべます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-498"><img src="./assets/roster/498.jpg" alt="XXD Panel 498 · 鈍線のさし色小画" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-498"><strong>498</strong> · 鈍線のさし色小画</a><br><sub>写真の主体を冷白の地に鈍い黒線で描き、一か所の鮮やかなさし色と二行の展示ラベルを添えます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-499"><img src="./assets/roster/499.jpg" alt="XXD Panel 499 · 平塗りと格子線の図鑑" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-499"><strong>499</strong> · 平塗りと格子線の図鑑</a><br><sub>写真を暖白の地に輪郭なしの平塗り主図と白描の線格子へ整え、右寄りの十字罫線で和風の図鑑カードに組みます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-500"><img src="./assets/roster/500.jpg" alt="XXD Panel 500 · かすれクレヨン手帖" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-500"><strong>500</strong> · かすれクレヨン手帖</a><br><sub>写真の背景を外し、純白の地に炭線とかすれクレヨンで描き、左側に斜めの手帖メモを添えます。</sub></td>
  </tr>
</table>

</details>

<details>
<summary><strong>501–514</strong></summary>

<table>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-501"><img src="./assets/roster/501.jpg" alt="XXD Panel 501 · 白黒クレヨンの小景" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-501"><strong>501</strong> · 白黒クレヨンの小景</a><br><sub>写真の日常風景を真っ白な地の上の白黒クレヨンの小景にまとめ、黒面と中抜きの輪郭を交互に響かせます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-502"><img src="./assets/roster/502.jpg" alt="XXD Panel 502 · ドット方眼の揺れ線手帳" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-502"><strong>502</strong> · ドット方眼の揺れ線手帳</a><br><sub>写真を暖かな白の微細ドット紙に描き直し、鈍い揺れ線とずれた平塗り、気ままなメモで日常手帳に仕立てます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-503"><img src="./assets/roster/503.jpg" alt="XXD Panel 503 · 白縁ドットコラージュ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-503"><strong>503</strong> · 白縁ドットコラージュ</a><br><sub>写真の主体を粗い白黒ドットの太い白縁切り抜きにし、鮮やかな弧帯と展示ラベル調の文字で組み上げます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-504"><img src="./assets/roster/504.jpg" alt="XXD Panel 504 · 二色の横しま手記" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-504"><strong>504</strong> · 二色の横しま手記</a><br><sub>写真を暖かな白地の太い黒線と鮮やかな横しまのマーカー絵にし、上に手書きの一文を添えます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-505"><img src="./assets/roster/505.jpg" alt="XXD Panel 505 · 枠ラベルの単線画" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-505"><strong>505</strong> · 枠ラベルの単線画</a><br><sub>写真を暖かな白地の単色・中抜きの均等な単線画にまとめ、上下に枠囲みの題と展示ラベルを配します。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-506"><img src="./assets/roster/506.jpg" alt="XXD Panel 506 · 網点のスリット窓" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-506"><strong>506</strong> · 網点のスリット窓</a><br><sub>写真の主役を近景で切り出し、段違いの角丸縦帯と円窓に単色の粗い網点で収めます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-507"><img src="./assets/roster/507.jpg" alt="XXD Panel 507 · 差し色の単線スケッチ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-507"><strong>507</strong> · 差し色の単線スケッチ</a><br><sub>写真の主体を暖かな白地の太い黒線スケッチにし、乾いた平塗りの差し色と上下の短い手帖見出しを添えます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-508"><img src="./assets/roster/508.jpg" alt="XXD Panel 508 · 水玉透かしステンシル" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-508"><strong>508</strong> · 水玉透かしステンシル</a><br><sub>写真を水玉の白地に描く日本のステンシル風平塗りに変え、抜き穴から水玉が透けます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-509"><img src="./assets/roster/509.jpg" alt="XXD Panel 509 · 震え線の展示ラベル" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-509"><strong>509</strong> · 震え線の展示ラベル</a><br><sub>写真の主体を淡く暖かい素地の小さな震え線の白描にまとめ、同じペンで題と展示注記を添えます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-510"><img src="./assets/roster/510.jpg" alt="XXD Panel 510 · 網点切り抜きコラージュ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-510"><strong>510</strong> · 網点切り抜きコラージュ</a><br><sub>写真の主体を白黒の網点切り抜きにして手描き小物を添え、暖かな白地のパステルコラージュに重ねます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-511"><img src="./assets/roster/511.jpg" alt="XXD Panel 511 · ポップ切り貼り落書き" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-511"><strong>511</strong> · ポップ切り貼り落書き</a><br><sub>写真の主役を太い黒インクの素朴な落書きにまとめ、鮮やかな多角形の色片の上へ軽快にコラージュします。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-512"><img src="./assets/roster/512.jpg" alt="XXD Panel 512 · 黒地の霧影と星芒" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-512"><strong>512</strong> · 黒地の霧影と星芒</a><br><sub>写真の主体を真っ黒な地の光る霧影シルエットにし、鮮やかな鋭い星芒で縦に貫きます。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-513"><img src="./assets/roster/513.jpg" alt="XXD Panel 513 · チェッカー柄ポップコラージュ" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-513"><strong>513</strong> · チェッカー柄ポップコラージュ</a><br><sub>写真の主役をリアルに切り抜いて純白地の双弧チェッカー柄に重ね、フラットな挿絵とステッカー風の文字を添えます。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-514"><img src="./assets/roster/514.jpg" alt="XXD Panel 514 · 絡み線と折れ色帯" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-514"><strong>514</strong> · 絡み線と折れ色帯</a><br><sub>写真の焦点を彩りと黒の乱れ線の塊にほどき、周囲を折れ色帯と素白の抜けで描きます。</sub></td>
  </tr>
</table>

</details>

<!-- xxd-soldier-roster:end -->

## よくある質問

**全部インストールする必要がありますか？** いいえ。好きなものだけで大丈夫です。未インストールのスタイルも「未インストール」と明示して紹介・推薦し、インストールすれば画像を作れます。

**どうやって合うスタイルを判断しますか？** 写真に写っているもの（主役、場面、色、文字）と、あなたが伝えた用途や雰囲気を、各スタイルの説明と照らし合わせて選び、理由を伝えます。人の外見から国籍や好みを推測することはしません。

**スタイルが混ざりませんか？** 混ざりません。1 枚の画像は 1 つのスタイルにだけ渡され、そのスタイル自身の原文プロンプトで描かれます。

**スタイルを直接使うのとの違いは？** 欲しいスタイルが決まっているなら、その番号の Skill を直接使うのが最速です。迷っているとき、比べたいとき、フォルダごと処理したいときはカタログを使ってください。

**まとめて処理すると混ざりませんか？** 混ざりません。写真ごとに個別に生成し、ほかの写真の色、文字、構図を借りません。設定は一括で 1 回だけ聞きます。

**写真はどこに送られますか？** エージェントが使う画像モデルにだけ送られます。Skill はほかへアップロードせず、接続先やキーも表示しません。

## 画像生成の設定

`gpt-image-2`（または互換モデル）を提供する OpenAI 互換 API とその API キーが必要です。次の手順は別の設定ファイルを作るので、Codex 本体の設定には影響しません：

```bash
mkdir -p ~/.xxd-imagegen
cat > ~/.xxd-imagegen/config.toml <<'EOF'
model_provider = "image"

[model_providers.image]
base_url = "https://api.openai.com/v1"   # または互換エンドポイント
env_key = "XXD_IMAGE_API_KEY"
EOF

# ~/.zshrc か ~/.bashrc に書き、エージェントからも読めるようにする
echo 'export XXD_IMAGEGEN_CODEX_DIR=~/.xxd-imagegen' >> ~/.zshrc
echo 'export XXD_IMAGE_API_KEY=あなたのキー' >> ~/.zshrc
```

ターミナルとエージェントを開き直してから、この Skill のフォルダで一度確認します：

```bash
python3 scripts/canonical/configured_imagegen.py probe
```

`"ok":true` なら成功です。結果は使えるかどうかだけで、接続先やキーは表示されません。Codex がすでに互換 API で画像を生成できるなら、この手順は不要です。

## パラメータ

カタログは単体のスタイルと同じ生成パラメータ（`--mode` `--size` `--text` `--locale` `--wallpaper` `--out`）を受け取り、そのまま各スタイルに渡します。詳しくは各スタイルの README の「パラメータ一覧」を見てください。`--prefs last|edit|new|off|clear` で前回の設定を使う、変える、無視することもできます。記録するのはレイアウト、サイズ、文字の方式と言語だけで、写真、文字、選んだスタイル、キーは残しません。

## メンテナンス担当者へ

このリポジトリには、シリーズ全体で共有するルールとスクリプトも入っています。各スタイルのリポジトリにはその写しがあります。

| ファイル | 用途 |
|---|---|
| `references/soldier-runtime.md` | 全スタイル共通の生成ルール。各スタイルのリポジトリに同期されます |
| `references/panel-catalog.md` | 推薦と検索のための番号目録。画像生成のプロンプトではありません |
| `references/readme-profile-guide.md` | スタイルの `readme-profile.json` の書き方 |
| `scripts/build_soldier_readme.py` | プロフィールから 5 言語の README、SKILL の説明、`openai.yaml` を生成 |
| `scripts/build_general_readme.py` | このページとスタイル一覧を生成 |
| `scripts/soldier_runtime.py` | 共通ルールとスクリプトを全スタイルのリポジトリに同期・検査 |
| `scripts/readme_ads.py` | スタイル README の広告ブロックを検査 |
| `scripts/brief_intake.py` | 新しいスタイルを作る前に原文プロンプトを検査（指摘のみで書き換えません） |
| `scripts/unsplash_sample_sources.py` | サンプル用の Unsplash 写真を選ぶ |

<!-- xxd-general-ads:start -->
## 広告情報｜XXD 有料サービスと会員制度

> **広告・商業情報に関する表示：** 以下の QR コード、会員制度、有料サービスへのリンクは小小東による広告情報です。スキャンや購入は完全に任意であり、このプロジェクトへのアクセスや利用には影響しません。


すべての将軍 Skills は年額 CNY 699 の共通会員特典に含まれ、別途購入は不要です。 [WeChat](https://xiaoxiaodong.pages.dev/assets/wechat-qr.png)

## 知識星球＋会員プロンプトライブラリ＋全将軍 Skills 会員 · 年額 699 元

[知識星球](https://wx.zsxq.com/group/15554814142882)、[小小東会員プロンプトライブラリ](https://vip.xiaoxiaodong.ai/)、全将軍 Skills 会員は同一の会員特典です。**一度の年会費で 3 つすべてが有効になり、重複して支払う必要はありません。** 知識星球から加入した場合は、小小東へ WeChat で連絡して会員プロンプトライブラリの引換コードを受け取れます。会員プロンプトライブラリから加入した場合は、小小東へ WeChat で連絡して知識星球への参加と全将軍 Skills 会員特典の開通ができます。
<!-- xxd-general-ads:end -->

## ライセンス

**非商用は無料、商用には個別の許可が必要です。** 本プロジェクト（Skill、オリジナルプロンプト、スクリプト、ドキュメント）は [PolyForm Noncommercial 1.0.0](LICENSE) で提供しています。ソースは公開していますが、OSI の定義するオープンソースではありません。

- **無料：** 個人の学習や趣味の制作。自分の写真から画像を作り、手元に残したり個人アカウントで共有したりすること（広告、案件投稿、商品紹介を除く）。LICENSE を添えた非商用の改変と再配布。
- **個人の商用には許可が必要：** 依頼を受けた有償制作、広告や商品紹介のコンテンツ、少量のグッズ販売、有料講座やコミュニティでの利用。通常は相談に応じ、作者の書面での確認を基準とします。
- **組織での利用は契約が必須：** 企業、スタジオ、MCN、ブランドなどによる商用利用すべて。社内利用や、アプリ・ウェブサイト・SaaS・API への組み込みも含みます。
- **許可しないもの：** Skill、プロンプト、サンプルの転売、改名、再パッケージしての公開。
- Xiaoxiaodong の会員には商用ライセンスは含まれません。サンプルの元写真の権利は各撮影者にあり、効果の紹介のためだけに掲載しています。

申請は Xiaoxiaodong の WeChat を追加し、「商用ライセンス」とお書きください。詳しい条件と QR コードは [商用ライセンスについて](COMMERCIAL.md)（中国語・英語）にあります。
