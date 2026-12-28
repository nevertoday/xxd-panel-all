<div align="center">

# XXD Panel All｜风格总目录

**514 种照片风格的总入口：给它照片和用途，它帮你挑风格、比风格、批量出图。**

<strong>简体中文</strong> · <a href="README.en.md">English</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ar.md">العربية</a>

</div>

<table>
  <tr>
    <td width="33%"><a href="https://github.com/nevertoday/xxd-panel-001"><img src="./assets/roster/001.jpg" alt="XXD Panel 001 · 抖动细黑线·干刷上色·旧杂志插图"></a></td>
    <td width="33%"><a href="https://github.com/nevertoday/xxd-panel-062"><img src="./assets/roster/062.jpg" alt="XXD Panel 062 · 歪扭黑线稿·单色点缀·素白记事本"></a></td>
    <td width="33%"><a href="https://github.com/nevertoday/xxd-panel-350"><img src="./assets/roster/350.jpg" alt="XXD Panel 350 · 彩虹软糖团·喷枪柔光·精灵出没图"></a></td>
  </tr>
</table>

## 这是什么

XXD Panel 是一组把照片重新画成海报、插画和壁纸的 AI Skill，一个编号一种风格，目前有 514 个，各自独立。`xxd-panel-all` 是它们的总入口，适合 Claude Code、Codex 等支持 Skills 的 Agent：

- **帮你选：** 给一张照片或一个主题，它从你装好的风格里推荐一个或三个，并说明为什么适合这张图。
- **帮你比：** 同一张照片用几种风格各出一张，放在一起看。
- **帮你批量：** 给一个文件夹，可以全部用同一种风格，也可以每张自动配最合适的风格。
- **它自己不画：** 真正出图的是各个编号的风格 Skill。总目录只负责挑选和分派，不会把几种风格混在一起。

## 三步用起来

**1. 安装总目录，再装几个你喜欢的风格。** 没装的风格它也能介绍和推荐，但要装上才能出图：

```bash
npx skills add https://github.com/nevertoday/xxd-panel-all --skill xxd-panel-all
npx skills add https://github.com/nevertoday/xxd-panel-001 --skill xxd-panel-001
```

一次装好几个：

```bash
for n in 001 062 350; do npx skills add https://github.com/nevertoday/xxd-panel-$n --skill xxd-panel-$n; done
```

装完重开一次 Agent 会话。

**2. 确认 Agent 能生图。** 这个 Skill 不自带生图模型，用的是你 Agent 的生图能力，首选 GPT Image 2。

- Codex 开着内置生图时直接能用。
- Claude Code 等没有内置生图的 Agent，需要接一个 OpenAI 兼容的生图接口，五分钟配好，见[没有内置生图怎么配](#没有内置生图怎么配)。

不确定也可以直接用。不能生图时 Skill 会先停下来告诉你，不会白跑。

**3. 发照片，说一句话：**

> 用 xxd-panel-all 看看这张照片适合哪几个风格，推荐三个并说说理由。

选定以后，它把照片交给那个风格的 Skill 出图；版式、比例、文字这些由那个风格接着问你。成品放在 `~/Desktop/xxd/xxd-panel-NNN/` 下。

## 常用说法

不用记参数，直接说就行：

| 你想要 | 直接这样说 |
|---|---|
| 推荐风格 | 这张照片适合哪个风格？推荐三个，说说理由 |
| 按感觉找 | 有没有黑白线条、留白很多的风格？ |
| 按用途找 | 想做手机壁纸，哪些风格合适？ |
| 指定编号 | 用 062 做这张照片 |
| 比较几种 | 用 001、062、350 各做一张给我比较 |
| 文件夹，同一风格 | 把这个文件夹全部用 014 做成上下对照 |
| 文件夹，自动配 | 这个文件夹里每张照片自动选最合适的风格 |
| 沿用上次 | 沿用上次的设置 |

## 全部风格

共 514 个。每张图是该风格的一张左右对照样张（左原照片，右设计），点图进入它的仓库，那里有更多样张和用法。

<!-- xxd-soldier-roster:start -->

<details open>
<summary><strong>001–050</strong></summary>

<table>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-001"><img src="./assets/roster/001.jpg" alt="XXD Panel 001 · 抖动细黑线·干刷上色·旧杂志插图" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-001"><strong>001</strong> · 抖动细黑线·干刷上色·旧杂志插图</a><br><sub>把一张照片画成轻盈、带纸感、有点笨拙幽默的复古手绘插画。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-002"><img src="./assets/roster/002.jpg" alt="XXD Panel 002 · 歪斜彩笔字·粉蜡笔干刷·绘本小画片" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-002"><strong>002</strong> · 歪斜彩笔字·粉蜡笔干刷·绘本小画片</a><br><sub>把照片画成带一点包豪斯几何、手抖轮廓和旧印刷错位的复古编辑插画。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-003"><img src="./assets/roster/003.jpg" alt="XXD Panel 003 · 带刺黑铁丝·连续线条勾勒·剧场节目单" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-003"><strong>003</strong> · 带刺黑铁丝·连续线条勾勒·剧场节目单</a><br><sub>把照片里的方向、牵连、压力和转机，收成一组安静又紧绷的黑色连续线。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-004"><img src="./assets/roster/004.jpg" alt="XXD Panel 004 · 半幅彩照·单色细线描·展览导览单" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-004"><strong>004</strong> · 半幅彩照·单色细线描·展览导览单</a><br><sub>把一个真实的城市或地点场景，提炼成精准单线、几何透视的收藏级线描海报。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-005"><img src="./assets/roster/005.jpg" alt="XXD Panel 005 · 深底开亮窗·丝网套印·童话洞洞书" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-005"><strong>005</strong> · 深底开亮窗·丝网套印·童话洞洞书</a><br><sub>把照片压成被大块暗色包住、只在关键处闪出亮色的童话版画。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-006"><img src="./assets/roster/006.jpg" alt="XXD Panel 006 · 粗纸细线画·丙烯平涂·艺术书函套" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-006"><strong>006</strong> · 粗纸细线画·丙烯平涂·艺术书函套</a><br><sub>把照片提炼成一个小小的主体，放在大片纸面留白里，像一本艺术书的封面。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-007"><img src="./assets/roster/007.jpg" alt="XXD Panel 007 · 白纸细黑字·局部拆解·采风手记" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-007"><strong>007</strong> · 白纸细黑字·局部拆解·采风手记</a><br><sub>把照片拆成一页小图、剖面和手写短句串起来的生活观察笔记。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-008"><img src="./assets/roster/008.jpg" alt="XXD Panel 008 · 粉彩拱桥·正交等距视角·解谜关卡" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-008"><strong>008</strong> · 粉彩拱桥·正交等距视角·解谜关卡</a><br><sub>把照片里的人和故事，转成明亮、安静、像纪念碑谷一样的粉彩不可能空间。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-009"><img src="./assets/roster/009.jpg" alt="XXD Panel 009 · 米纸小孤影·半调网点渐散·编号版画" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-009"><strong>009</strong> · 米纸小孤影·半调网点渐散·编号版画</a><br><sub>把照片压成一个极小的锚点，放在大片纸面里，用由密到疏的网点印出距离和空气。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-010"><img src="./assets/roster/010.jpg" alt="XXD Panel 010 · 粗黑剪影抠白·蜡笔干擦·童书篇章头" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-010"><strong>010</strong> · 粗黑剪影抠白·蜡笔干擦·童书篇章头</a><br><sub>把照片压成近白纸面上用粗黑蜡笔涂出来的童书剪影，只有黑和白。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-011"><img src="./assets/roster/011.jpg" alt="XXD Panel 011 · 游走黑细线·单点提色法·文艺片片头" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-011"><strong>011</strong> · 游走黑细线·单点提色法·文艺片片头</a><br><sub>把照片提炼成一根可以慢慢凝视的黑色连续细线，只留一点有意义的颜色。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-012"><img src="./assets/roster/012.jpg" alt="XXD Panel 012 · 单色密线影·几何网格构图·勘测图纸" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-012"><strong>012</strong> · 单色密线影·几何网格构图·勘测图纸</a><br><sub>让照片主体从一片单色高密线场中聚合显形，外围由几何秩序的细线向外散开。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-013"><img src="./assets/roster/013.jpg" alt="XXD Panel 013 · 锯齿边淡彩·隐性网格排版·旅行票根" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-013"><strong>013</strong> · 锯齿边淡彩·隐性网格排版·旅行票根</a><br><sub>把照片收进一张左边水彩、右边票根、像被好好收藏的旅行票据。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-014"><img src="./assets/roster/014.jpg" alt="XXD Panel 014 · 折痕大字母·立体折纸·展厅微缩景" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-014"><strong>014</strong> · 折痕大字母·立体折纸·展厅微缩景</a><br><sub>把照片重构成一件看得见折痕、切边和纸纤维的当代折纸雕塑。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-015"><img src="./assets/roster/015.jpg" alt="XXD Panel 015 · 纯色几何块·编辑式排版·展览图录" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-015"><strong>015</strong> · 纯色几何块·编辑式排版·展览图录</a><br><sub>把照片拆开、筛选、重组成几块几何形和一套精致的编辑小字，像艺术书里的一页。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-016"><img src="./assets/roster/016.jpg" alt="XXD Panel 016 · 墨点卷风浪·单色丝网印刷·气象观测图" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-016"><strong>016</strong> · 墨点卷风浪·单色丝网印刷·气象观测图</a><br><sub>把照片里真正发生的事，压缩成一个极小的主体和围绕它的一场运动。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-017"><img src="./assets/roster/017.jpg" alt="XXD Panel 017 · 粗黑手绘线·纯色平涂·漫游小册子" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-017"><strong>017</strong> · 粗黑手绘线·纯色平涂·漫游小册子</a><br><sub>把照片画成粗糙黑线描边、明亮纯色平涂的韩式稚拙编辑插画。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-018"><img src="./assets/roster/018.jpg" alt="XXD Panel 018 · 哑光色块层·多层剪纸·橱窗小戏台" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-018"><strong>018</strong> · 哑光色块层·多层剪纸·橱窗小戏台</a><br><sub>用一个剪纸主体、几层前中后纸片和一套精密小字，把照片重做成手工层叠剪纸。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-019"><img src="./assets/roster/019.jpg" alt="XXD Panel 019 · 粗体大标题·限定套色平涂·老式宣传画" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-019"><strong>019</strong> · 粗体大标题·限定套色平涂·老式宣传画</a><br><sub>把照片里的主体和关系，重构成仍然认得出来的复古现代主义平面插画。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-020"><img src="./assets/roster/020.jpg" alt="XXD Panel 020 · 斜刮油彩岛·油画刀厚涂·粗纸浮雕画" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-020"><strong>020</strong> · 斜刮油彩岛·油画刀厚涂·粗纸浮雕画</a><br><sub>把照片里的主体和故事，做成长在一块厚涂颜料里、摸得到的立体微缩场景。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-021"><img src="./assets/roster/021.jpg" alt="XXD Panel 021 · 黑块墨线稿·破框构图·电影分镜卡" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-021"><strong>021</strong> · 黑块墨线稿·破框构图·电影分镜卡</a><br><sub>让照片主体从一块纯黑矩形里探出身来，用抖动的黑线和白色负形画成，只有黑白灰。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-022"><img src="./assets/roster/022.jpg" alt="XXD Panel 022 · 纯黑方块·破框构图·专栏插画原稿" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-022"><strong>022</strong> · 纯黑方块·破框构图·专栏插画原稿</a><br><sub>让照片主体用流畅线稿从一块纯黑矩形里越界而出，只在最关键的一处点上颜色。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-023"><img src="./assets/roster/023.jpg" alt="XXD Panel 023 · 花窗叠枝影·漫射柔焦·园林影壁" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-023"><strong>023</strong> · 花窗叠枝影·漫射柔焦·园林影壁</a><br><sub>把照片放进一扇按主体挑选的中式窗里，像阳光透过窗棂落在一面浅色墙上。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-024"><img src="./assets/roster/024.jpg" alt="XXD Panel 024 · 浅色窄长条·破框构图·品牌型录" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-024"><strong>024</strong> · 浅色窄长条·破框构图·品牌型录</a><br><sub>让照片里真实的物象穿过一扇窄长的浅色几何窗口，做成一张极简的高级商业海报。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-025"><img src="./assets/roster/025.jpg" alt="XXD Panel 025 · 粉彩大剪影·正负形镂空·艺术展门票" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-025"><strong>025</strong> · 粉彩大剪影·正负形镂空·艺术展门票</a><br><sub>把照片做成一张一眼看见主体、第二眼才发现藏着另一幅画面的莫兰迪丝网版画。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-026"><img src="./assets/roster/026.jpg" alt="XXD Panel 026 · 微凸沙色块·浅浮雕压印·画廊招贴" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-026"><strong>026</strong> · 微凸沙色块·浅浮雕压印·画廊招贴</a><br><sub>把照片里的事实，转成安静、温和、仍能一眼认出的几何秩序。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-027"><img src="./assets/roster/027.jpg" alt="XXD Panel 027 · 素白暗纹·厚纸浅浮雕·烫金纪念封" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-027"><strong>027</strong> · 素白暗纹·厚纸浅浮雕·烫金纪念封</a><br><sub>把照片压印成一张乳白厚纸上的东方博物馆式浅浮雕，只在关键处点一点哑金。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-028"><img src="./assets/roster/028.jpg" alt="XXD Panel 028 · 厚边方底板·等距轴测·案头小沙盘" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-028"><strong>028</strong> · 厚边方底板·等距轴测·案头小沙盘</a><br><sub>把照片安放成一件用原图配色画出的等距纸上微缩模型，像一座小小的建筑沙盘。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-029"><img src="./assets/roster/029.jpg" alt="XXD Panel 029 · 粗纸米白轮廓·蜡粉笔手绘·画室试笔纸" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-029"><strong>029</strong> · 粗纸米白轮廓·蜡粉笔手绘·画室试笔纸</a><br><sub>把照片画成一块横向低饱和色块上的松弛蜡粉笔手绘，配一句随手写下的短句。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-030"><img src="./assets/roster/030.jpg" alt="XXD Panel 030 · 干花与枯树枝·色块破框构图·腊叶台纸" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-030"><strong>030</strong> · 干花与枯树枝·色块破框构图·腊叶台纸</a><br><sub>用真实的叶片、花瓣、枝条、果实、种子、草茎和树皮，把照片主体重新拼出来。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-031"><img src="./assets/roster/031.jpg" alt="XXD Panel 031 · 碎墨大色圆·干刷丝网印·棉纸拓片" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-031"><strong>031</strong> · 碎墨大色圆·干刷丝网印·棉纸拓片</a><br><sub>先读懂照片背后的寓意，再提炼成一个几何严谨、带拓印粗粝感的核心母题。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-032"><img src="./assets/roster/032.jpg" alt="XXD Panel 032 · 字母嵌剪影·字图同构·首饰盒内衬" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-032"><strong>032</strong> · 字母嵌剪影·字图同构·首饰盒内衬</a><br><sub>把照片主体最关键的特征，做进一枚定制字标的字母结构里。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-033"><img src="./assets/roster/033.jpg" alt="XXD Panel 033 · 巨字叠主角·撕纸拼贴·风尚特刊" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-033"><strong>033</strong> · 巨字叠主角·撕纸拼贴·风尚特刊</a><br><sub>把一张照片变成鲜明、浓郁、层次清楚的现代杂志封面拼贴。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-034"><img src="./assets/roster/034.jpg" alt="XXD Panel 034 · 断墨橡皮章·专色套印·田野采集标签" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-034"><strong>034</strong> · 断墨橡皮章·专色套印·田野采集标签</a><br><sub>把照片提炼成一枚小小的多色橡皮章，配上一段安静的田野注释。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-035"><img src="./assets/roster/035.jpg" alt="XXD Panel 035 · 明艳塑料砖·体素拼搭·潮玩收藏盒" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-035"><strong>035</strong> · 明艳塑料砖·体素拼搭·潮玩收藏盒</a><br><sub>把照片主体搭成一件明艳、一眼能认出来的像素积木收藏品。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-036"><img src="./assets/roster/036.jpg" alt="XXD Panel 036 · 淡彩水晕·连续单线勾勒·花店心意卡" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-036"><strong>036</strong> · 淡彩水晕·连续单线勾勒·花店心意卡</a><br><sub>用几根连续细线画出照片里的关系，让透明的色彩在纸上慢慢流动。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-037"><img src="./assets/roster/037.jpg" alt="XXD Panel 037 · 白边金线·珐琅填色·帆布包别针" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-037"><strong>037</strong> · 白边金线·珐琅填色·帆布包别针</a><br><sub>把一段旅途的照片做成一枚可收藏的流金珐琅徽章。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-038"><img src="./assets/roster/038.jpg" alt="XXD Panel 038 · 毛边格纹补丁·手工贴布绣·棉麻手帕" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-038"><strong>038</strong> · 毛边格纹补丁·手工贴布绣·棉麻手帕</a><br><sub>把照片和它没说出口的情绪，缝成一幅温暖的手工拼布贴画。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-039"><img src="./assets/roster/039.jpg" alt="XXD Panel 039 · 拖尾长丝线·长短针刺绣·真丝绣绷" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-039"><strong>039</strong> · 拖尾长丝线·长短针刺绣·真丝绣绷</a><br><sub>从照片里只挑一个最值得留下的意象，绣进一片灵动的丝光里。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-040"><img src="./assets/roster/040.jpg" alt="XXD Panel 040 · 黑线火柴人·实拍混搭手绘·单格漫画" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-040"><strong>040</strong> · 黑线火柴人·实拍混搭手绘·单格漫画</a><br><sub>留下照片里最值得记住的真实主体，让几个黑线小人围着它演一场小戏。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-041"><img src="./assets/roster/041.jpg" alt="XXD Panel 041 · 米白立体块·等距视角重构·发明家笔记" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-041"><strong>041</strong> · 米白立体块·等距视角重构·发明家笔记</a><br><sub>把照片主体和一个来自照片的主题隐喻，搭成一张清透的等距研究图。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-042"><img src="./assets/roster/042.jpg" alt="XXD Panel 042 · 悬空叠层·轴测结构拆解·精装书彩版" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-042"><strong>042</strong> · 悬空叠层·轴测结构拆解·精装书彩版</a><br><sub>沿着真实结构把照片主体分层展开，画成一张能重新组装的水彩研究图。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-043"><img src="./assets/roster/043.jpg" alt="XXD Panel 043 · 白色肥皂沫·垂直平拍·暗房显影盘" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-043"><strong>043</strong> · 白色肥皂沫·垂直平拍·暗房显影盘</a><br><sub>用真实的白色皂沫，在一块深色湿润的平面上重新描出照片主体。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-044"><img src="./assets/roster/044.jpg" alt="XXD Panel 044 · 起皱金片剪影·平面压印·黑卡酒单" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-044"><strong>044</strong> · 起皱金片剪影·平面压印·黑卡酒单</a><br><sub>把照片主体最关键的形态，压成深色底面上的一层薄薄纯金。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-045"><img src="./assets/roster/045.jpg" alt="XXD Panel 045 · 柔彩圆角块·等轴测重构·微缩沙盘" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-045"><strong>045</strong> · 柔彩圆角块·等轴测重构·微缩沙盘</a><br><sub>把照片主体重新搭成一件圆润、可触、颜色温柔的积木雕塑。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-046"><img src="./assets/roster/046.jpg" alt="XXD Panel 046 · 晴色小岛·刮刀厚涂·奶油裱花蛋糕" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-046"><strong>046</strong> · 晴色小岛·刮刀厚涂·奶油裱花蛋糕</a><br><sub>把照片重构成一座明亮、鲜活、摸得到颜料厚度的厚涂微景观。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-047"><img src="./assets/roster/047.jpg" alt="XXD Panel 047 · 凸起颜料岛·等轴测透视·地标微缩模型" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-047"><strong>047</strong> · 凸起颜料岛·等轴测透视·地标微缩模型</a><br><sub>让照片主体变成一件精致的轴测微缩模型，站进一块有生命的厚涂色域。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-048"><img src="./assets/roster/048.jpg" alt="XXD Panel 048 · 半透明外壳·分层剖切法·专利说明书" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-048"><strong>048</strong> · 半透明外壳·分层剖切法·专利说明书</a><br><sub>让照片主体变得半透明，把它的结构逻辑画成一张清透的蓝图。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-049"><img src="./assets/roster/049.jpg" alt="XXD Panel 049 · 浅彩漏墨印·套色木刻·棉布茶巾" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-049"><strong>049</strong> · 浅彩漏墨印·套色木刻·棉布茶巾</a><br><sub>把照片里最动人的那部分，刻成一枚清新柔和的限色木刻版画。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-050"><img src="./assets/roster/050.jpg" alt="XXD Panel 050 · 雾蓝晴空景·极简矢量平涂·日系文件夹" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-050"><strong>050</strong> · 雾蓝晴空景·极简矢量平涂·日系文件夹</a><br><sub>把每张照片画成一张为它量身定制的空气蓝极简旅行海报。</sub></td>
  </tr>
</table>

</details>

<details>
<summary><strong>051–100</strong></summary>

<table>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-051"><img src="./assets/roster/051.jpg" alt="XXD Panel 051 · 悬空薄底板·多层卡纸拼搭·壁挂小搁架" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-051"><strong>051</strong> · 悬空薄底板·多层卡纸拼搭·壁挂小搁架</a><br><sub>把照片主体做成一件轻盈可触的手工纸艺微缩模型。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-052"><img src="./assets/roster/052.jpg" alt="XXD Panel 052 · 带影厚纸片·层叠纸雕·立体相框" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-052"><strong>052</strong> · 带影厚纸片·层叠纸雕·立体相框</a><br><sub>让照片里的世界变成手工纸艺微缩场景，轻轻悬浮在一条风景线上。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-053"><img src="./assets/roster/053.jpg" alt="XXD Panel 053 · 半截细墨线·局部点染·旅途手札" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-053"><strong>053</strong> · 半截细墨线·局部点染·旅途手札</a><br><sub>用观察式的钢笔线条和几处淡彩记下照片，在最恰当的地方停笔。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-054"><img src="./assets/roster/054.jpg" alt="XXD Panel 054 · 厚白边碎片·剪纸拼贴·书桌玻璃垫" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-054"><strong>054</strong> · 厚白边碎片·剪纸拼贴·书桌玻璃垫</a><br><sub>把一段记忆拆成一张主视觉和六枚大小不一的贴纸碎片。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-055"><img src="./assets/roster/055.jpg" alt="XXD Panel 055 · 雾蓝淡粉块·油画刀厚涂·无框布面画" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-055"><strong>055</strong> · 雾蓝淡粉块·油画刀厚涂·无框布面画</a><br><sub>把照片里的一束光、一个动作和一种空间关系，画成一幅温柔的绘画。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-056"><img src="./assets/roster/056.jpg" alt="XXD Panel 056 · 杏黄灰蓝色块·不透明水粉·唱片内页卡" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-056"><strong>056</strong> · 杏黄灰蓝色块·不透明水粉·唱片内页卡</a><br><sub>只留下照片里一个核心意象，在巨大留白里用稚拙笔触和暖冷跳色重新画出来。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-057"><img src="./assets/roster/057.jpg" alt="XXD Panel 057 · 阶梯彩方块·轴线网格排布·街区规划图" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-057"><strong>057</strong> · 阶梯彩方块·轴线网格排布·街区规划图</a><br><sub>用几何块面和有秩序的马赛克，把照片重组成一幅安静而温暖的现代拼贴。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-058"><img src="./assets/roster/058.jpg" alt="XXD Panel 058 · 雾蓝拱门·建筑轴线构图·梦境图纸" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-058"><strong>058</strong> · 雾蓝拱门·建筑轴线构图·梦境图纸</a><br><sub>读懂照片在暗示什么，用严谨的几何把它搭成一幅诗意的观念景观。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-059"><img src="./assets/roster/059.jpg" alt="XXD Panel 059 · 浅蓝粉霞天色·不透明水粉·睡前绘本" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-059"><strong>059</strong> · 浅蓝粉霞天色·不透明水粉·睡前绘本</a><br><sub>把照片里没说出口的故事，画成一页温暖、童真又聪明的寓言绘本。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-060"><img src="./assets/roster/060.jpg" alt="XXD Panel 060 · 半散黑影·粗网点稀释·哲学书腰封" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-060"><strong>060</strong> · 半散黑影·粗网点稀释·哲学书腰封</a><br><sub>用一到三个黑色形体和巨大的留白，把照片提炼成一页安静而有回声的视觉哲思。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-061"><img src="./assets/roster/061.jpg" alt="XXD Panel 061 · 淡彩碎画片·即兴排版·心情剪报" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-061"><strong>061</strong> · 淡彩碎画片·即兴排版·心情剪报</a><br><sub>把照片重组成几块散落在纸面上、彼此呼应的视觉记忆片段。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-062"><img src="./assets/roster/062.jpg" alt="XXD Panel 062 · 歪扭黑线稿·单色点缀·素白记事本" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-062"><strong>062</strong> · 歪扭黑线稿·单色点缀·素白记事本</a><br><sub>用稚拙黑线和一枚原照片里的颜色，画出照片里最值得记住的瞬间。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-063"><img src="./assets/roster/063.jpg" alt="XXD Panel 063 · 阶梯柔色块·局部像素偏移·毛衣提花稿" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-063"><strong>063</strong> · 阶梯柔色块·局部像素偏移·毛衣提花稿</a><br><sub>把照片重组成一个像素大轮廓和几块柔和色块之间的小小隐喻。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-064"><img src="./assets/roster/064.jpg" alt="XXD Panel 064 · 毛边旧纸片·手撕拼贴·干花标本夹" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-064"><strong>064</strong> · 毛边旧纸片·手撕拼贴·干花标本夹</a><br><sub>把照片变成一页安静、残缺、带时间感的旧纸拼贴档案。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-065"><img src="./assets/roster/065.jpg" alt="XXD Panel 065 · 斜排小铅字·手绘错位套色·书店荐书卡" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-065"><strong>065</strong> · 斜排小铅字·手绘错位套色·书店荐书卡</a><br><sub>用一根黑线搭骨架，再用照片里的两种颜色画出错位套色的手绘线稿。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-066"><img src="./assets/roster/066.jpg" alt="XXD Panel 066 · 歪线配短话·低饱和平涂·素纸小日签" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-066"><strong>066</strong> · 歪线配短话·低饱和平涂·素纸小日签</a><br><sub>用松弛的黑线和柔和平涂色，把照片里的动作和关系画成一个童真小故事。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-067"><img src="./assets/roster/067.jpg" alt="XXD Panel 067 · 红蓝蜡笔画·徒手抖线速写·随身观察本" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-067"><strong>067</strong> · 红蓝蜡笔画·徒手抖线速写·随身观察本</a><br><sub>只用红蓝两色手绘墨，把照片里的一个有趣瞬间记成一页私人观察笔记。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-068"><img src="./assets/roster/068.jpg" alt="XXD Panel 068 · 淡彩带红印·计白当黑·宣纸信笺" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-068"><strong>068</strong> · 淡彩带红印·计白当黑·宣纸信笺</a><br><sub>用写意墨线、淡彩和大片留白，以东方的眼光重新画一张照片。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-069"><img src="./assets/roster/069.jpg" alt="XXD Panel 069 · 鲜亮斜色带·宽排刷干刷·潮牌开季海报" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-069"><strong>069</strong> · 鲜亮斜色带·宽排刷干刷·潮牌开季海报</a><br><sub>用几笔宽大的粗刷刷出一扇画窗，让照片里的主体带着鲜亮色彩从笔触里走出来。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-070"><img src="./assets/roster/070.jpg" alt="XXD Panel 070 · 亮彩宽刷痕·水粉厚涂·手工小画片" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-070"><strong>070</strong> · 亮彩宽刷痕·水粉厚涂·手工小画片</a><br><sub>把照片里的主体画成一座小小的明亮岛屿，安放在大片暖白里。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-071"><img src="./assets/roster/071.jpg" alt="XXD Panel 071 · 斜行手写字·粉蜡笔擦染·花种纸袋" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-071"><strong>071</strong> · 斜行手写字·粉蜡笔擦染·花种纸袋</a><br><sub>把照片化成几片漂浮在近白纸面上的粉彩记忆，配一段松弛的手写诗句。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-072"><img src="./assets/roster/072.jpg" alt="XXD Panel 072 · 清亮淡彩色块·局部柔焦·磨砂玻璃窗" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-072"><strong>072</strong> · 清亮淡彩色块·局部柔焦·磨砂玻璃窗</a><br><sub>把照片抽象成一组明亮的雾面玻璃几何，有的清晰，有的朦胧。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-073"><img src="./assets/roster/073.jpg" alt="XXD Panel 073 · 细密脚手架·等距视图·微缩工地模型" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-073"><strong>073</strong> · 细密脚手架·等距视图·微缩工地模型</a><br><sub>把照片重建成一座被剖开、搭着脚手架的等距微缩建筑模型。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-074"><img src="./assets/roster/074.jpg" alt="XXD Panel 074 · 圆角大方块·哑光伪立体·石膏扩香石" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-074"><strong>074</strong> · 圆角大方块·哑光伪立体·石膏扩香石</a><br><sub>把照片里的主体和情绪提炼成一枚正面、哑光、有立体层次的圆角方形图标。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-075"><img src="./assets/roster/075.jpg" alt="XXD Panel 075 · 不规则淡彩·深色蜡笔速写·衣柜香片" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-075"><strong>075</strong> · 不规则淡彩·深色蜡笔速写·衣柜香片</a><br><sub>用深色蜡笔在米白手工纸上，留下照片里最值得记住的那一笔。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-076"><img src="./assets/roster/076.jpg" alt="XXD Panel 076 · 浅彩蜡笔块·叠线找形·诗集书衣" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-076"><strong>076</strong> · 浅彩蜡笔块·叠线找形·诗集书衣</a><br><sub>用粗粝的深色蜡笔和明亮的马卡龙色块，把照片画成一段有人情味的旅行记忆。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-077"><img src="./assets/roster/077.jpg" alt="XXD Panel 077 · 马卡龙纸块·纸雕拼贴·文创装饰画" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-077"><strong>077</strong> · 马卡龙纸块·纸雕拼贴·文创装饰画</a><br><sub>把照片做成一页有纸张层次、柔和投影和英文排版的纸雕旅行杂志。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-078"><img src="./assets/roster/078.jpg" alt="XXD Panel 078 · 香槟金细线·活版深压印·香水礼盒" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-078"><strong>078</strong> · 香槟金细线·活版深压印·香水礼盒</a><br><sub>把照片最关键的轮廓画成细线，用香槟金箔深深压进暖米白棉纸里。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-079"><img src="./assets/roster/079.jpg" alt="XXD Panel 079 · 出头细墨线·钢笔淡彩·画刊排版稿" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-079"><strong>079</strong> · 出头细墨线·钢笔淡彩·画刊排版稿</a><br><sub>用几何直线、自由墨线和几处淡彩，把照片画成一页像在现场画到一半的速写。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-080"><img src="./assets/roster/080.jpg" alt="XXD Panel 080 · 钝笔大色块·数字水粉平涂·厨房挂画" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-080"><strong>080</strong> · 钝笔大色块·数字水粉平涂·厨房挂画</a><br><sub>用柔软的有机形状和植物色水粉，把照片的情绪和一个小小隐喻放进大片留白里。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-081"><img src="./assets/roster/081.jpg" alt="XXD Panel 081 · 鲜亮细彩线·孔版印刷·小店餐垫纸" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-081"><strong>081</strong> · 鲜亮细彩线·孔版印刷·小店餐垫纸</a><br><sub>用两到四种照片里的颜色画等粗单线，把照片变成一张限色印刷的私人纪念海报。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-082"><img src="./assets/roster/082.jpg" alt="XXD Panel 082 · 水彩云托方台·轴测透视·手绘桌游盘" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-082"><strong>082</strong> · 水彩云托方台·轴测透视·手绘桌游盘</a><br><sub>让照片里唯一的主角带着稚拙的立体感，从一片不规则水彩里站起来。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-083"><img src="./assets/roster/083.jpg" alt="XXD Panel 083 · 蜡笔小怪人·稚拙涂鸦法·挂耳咖啡包" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-083"><strong>083</strong> · 蜡笔小怪人·稚拙涂鸦法·挂耳咖啡包</a><br><sub>只留下照片里一个主体，把它最好笑的那点性格故意画丑、画笨，但一眼认得出。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-084"><img src="./assets/roster/084.jpg" alt="XXD Panel 084 · 轻墨细线·疏密点描·花草茶罐" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-084"><strong>084</strong> · 轻墨细线·疏密点描·花草茶罐</a><br><sub>用几何细线和疏密不一的小点，把照片画成一篇安静的城市随笔。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-085"><img src="./assets/roster/085.jpg" alt="XXD Panel 085 · 毛毡与纸牌·手工微缩搭建·定格小片场" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-085"><strong>085</strong> · 毛毡与纸牌·手工微缩搭建·定格小片场</a><br><sub>用黏土、毛毡、手剪纸和线绳，把照片搭成大片留白里一座小小的手工舞台。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-086"><img src="./assets/roster/086.jpg" alt="XXD Panel 086 · 断墨粗大字·限色丝网印·街角布告纸" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-086"><strong>086</strong> · 断墨粗大字·限色丝网印·街角布告纸</a><br><sub>只留下照片里三到五个关键信息，压成一幅留白先行的限色丝网版画。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-087"><img src="./assets/roster/087.jpg" alt="XXD Panel 087 · 朱红几何网·节点映射·手工绕线画" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-087"><strong>087</strong> · 朱红几何网·节点映射·手工绕线画</a><br><sub>把照片拆成一枚枚图钉，用朱红线绳连成一张看得见的关系地图。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-088"><img src="./assets/roster/088.jpg" alt="XXD Panel 088 · 碎字圆点拼形·解构式排版·活字印样" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-088"><strong>088</strong> · 碎字圆点拼形·解构式排版·活字印样</a><br><sub>用文字、标点和点阵把照片里的主体拼出来，远看是图，近看全是字。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-089"><img src="./assets/roster/089.jpg" alt="XXD Panel 089 · 彩铅小物件·散点式构图·随身速写本" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-089"><strong>089</strong> · 彩铅小物件·散点式构图·随身速写本</a><br><sub>把照片拆成一个主角和几片生活小碎片，排成一页松弛的私人手账。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-090"><img src="./assets/roster/090.jpg" alt="XXD Panel 090 · 满纸轨道虚线·图式抽象·研究手稿" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-090"><strong>090</strong> · 满纸轨道虚线·图式抽象·研究手稿</a><br><sub>不画照片里的东西，而是把它背后的关系和意义画成一张视觉思维地图。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-091"><img src="./assets/roster/091.jpg" alt="XXD Panel 091 · 单色蓝铅笔·交叉排线·口袋速写本" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-091"><strong>091</strong> · 单色蓝铅笔·交叉排线·口袋速写本</a><br><sub>只用一支蓝笔，把照片画成一页观察到足够就停笔的旅行速写。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-092"><img src="./assets/roster/092.jpg" alt="XXD Panel 092 · 黑墨暗影块·交叉排线·副刊插画" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-092"><strong>092</strong> · 黑墨暗影块·交叉排线·副刊插画</a><br><sub>把照片画成松散轮廓、多种排线和大片留白的黑白钢笔线描。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-093"><img src="./assets/roster/093.jpg" alt="XXD Panel 093 · 撞色几何块·哑光水粉平涂·艺术拼图盒" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-093"><strong>093</strong> · 撞色几何块·哑光水粉平涂·艺术拼图盒</a><br><sub>把照片压缩成明亮、哑光、边缘略带手感的现代主义几何色块。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-094"><img src="./assets/roster/094.jpg" alt="XXD Panel 094 · 花角细线框·双色套印·旧书卷首画" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-094"><strong>094</strong> · 花角细线框·双色套印·旧书卷首画</a><br><sub>把照片画成一页细墨线、一种专色和大片留白的旧书插图。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-095"><img src="./assets/roster/095.jpg" alt="XXD Panel 095 · 黑线配红标·专色技术线描·零件目录" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-095"><strong>095</strong> · 黑线配红标·专色技术线描·零件目录</a><br><sub>用黑色技术细线、红色专色和几张小图解，把照片里的东西讲清楚。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-096"><img src="./assets/roster/096.jpg" alt="XXD Panel 096 · 黑墨印彩纸·钢笔排线·电台通联卡" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-096"><strong>096</strong> · 黑墨印彩纸·钢笔排线·电台通联卡</a><br><sub>把照片变成一张像真的被打字、复印、寄出过的老式 QSL 通信卡。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-097"><img src="./assets/roster/097.jpg" alt="XXD Panel 097 · 歪字配黑线·双色专色印刷·老式邮购单" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-097"><strong>097</strong> · 歪字配黑线·双色专色印刷·老式邮购单</a><br><sub>把照片压缩成一张有用、有点好笑、像老说明卡的双色图解。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-098"><img src="./assets/roster/098.jpg" alt="XXD Panel 098 · 清亮水彩块·松散墨线勾边·手绘同学录" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-098"><strong>098</strong> · 清亮水彩块·松散墨线勾边·手绘同学录</a><br><sub>把照片重新讲成一页明亮、松弛、故意不完美的绘本插画。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-099"><img src="./assets/roster/099.jpg" alt="XXD Panel 099 · 网点大粗字·粗黑线平涂·精酿罐身标" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-099"><strong>099</strong> · 网点大粗字·粗黑线平涂·精酿罐身标</a><br><sub>把照片里的主角设计成一个好记的吉祥物，配一行超大字做背景。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-100"><img src="./assets/roster/100.jpg" alt="XXD Panel 100 · 浓彩大色块·油画棒干擦·市集帆布袋" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-100"><strong>100</strong> · 浓彩大色块·油画棒干擦·市集帆布袋</a><br><sub>把照片讲成一个有蜡笔颗粒、有生活感的稚拙民艺小故事。</sub></td>
  </tr>
</table>

</details>

<details>
<summary><strong>101–150</strong></summary>

<table>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-101"><img src="./assets/roster/101.jpg" alt="XXD Panel 101 · 九宫格小物·蜡笔涂鸦·一页手帐" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-101"><strong>101</strong> · 九宫格小物·蜡笔涂鸦·一页手帐</a><br><sub>把一张照片拆成九个值得记住的小涂鸦，排成一页私人手帐。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-102"><img src="./assets/roster/102.jpg" alt="XXD Panel 102 · 大号英文字·扁平几何概括·影展主视觉" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-102"><strong>102</strong> · 大号英文字·扁平几何概括·影展主视觉</a><br><sub>把照片提炼成一枚清透、安静、带点生命力的几何图形。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-103"><img src="./assets/roster/103.jpg" alt="XXD Panel 103 · 毛边大色块·手工剪贴拼合·街头招贴" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-103"><strong>103</strong> · 毛边大色块·手工剪贴拼合·街头招贴</a><br><sub>把照片拆成鲜亮的大色块和粗糙手绘线，重新拼成一幅抽象画。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-104"><img src="./assets/roster/104.jpg" alt="XXD Panel 104 · 亮色弧环·半调网点印刷·独立小报" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-104"><strong>104</strong> · 亮色弧环·半调网点印刷·独立小报</a><br><sub>把照片提炼成网点组成的形体、几道彩色线条和安静的留白。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-105"><img src="./assets/roster/105.jpg" alt="XXD Panel 105 · 粗撕彩纸块·孔版漏印·幼儿园墙报" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-105"><strong>105</strong> · 粗撕彩纸块·孔版漏印·幼儿园墙报</a><br><sub>只挑出照片里最美的一幕，做成一张安静的极简纸片拼贴。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-106"><img src="./assets/roster/106.jpg" alt="XXD Panel 106 · 粉彩大方格·限定色板像素·十字绣图样" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-106"><strong>106</strong> · 粉彩大方格·限定色板像素·十字绣图样</a><br><sub>把照片删到只剩两三个关键形状，再用柔和的粉彩像素重新记住它。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-107"><img src="./assets/roster/107.jpg" alt="XXD Panel 107 · 浅彩色块嵌句·以图代词·画谜填空卷" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-107"><strong>107</strong> · 浅彩色块嵌句·以图代词·画谜填空卷</a><br><sub>把照片里的花、窗、路和风画成小图，替换句子里的词，拼成一句能读懂的短诗。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-108"><img src="./assets/roster/108.jpg" alt="XXD Panel 108 · 手剪彩纸块·套色丝网印·新派年画" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-108"><strong>108</strong> · 手剪彩纸块·套色丝网印·新派年画</a><br><sub>把照片里最好认的形状，剪成一枚安静、有民艺味的彩纸拼贴。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-109"><img src="./assets/roster/109.jpg" alt="XXD Panel 109 · 柔彩大方块·几何拼贴构成·硬壳笔记本" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-109"><strong>109</strong> · 柔彩大方块·几何拼贴构成·硬壳笔记本</a><br><sub>把照片拆成几块完整的大方块，再用柔和的颜色拼回一个好认的形象。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-110"><img src="./assets/roster/110.jpg" alt="XXD Panel 110 · 实景切片·亚克力包边·游记路线图" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-110"><strong>110</strong> · 实景切片·亚克力包边·游记路线图</a><br><sub>把照片里值得记住的小物，整理成一张有路线、有留白的生活地图。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-111"><img src="./assets/roster/111.jpg" alt="XXD Panel 111 · 毛边棉麻片·粗线平针绣·布艺小挂画" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-111"><strong>111</strong> · 毛边棉麻片·粗线平针绣·布艺小挂画</a><br><sub>把照片里最值得记住的关系，缝成一枚有温度的布艺拼贴。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-112"><img src="./assets/roster/112.jpg" alt="XXD Panel 112 · 毛边横条色块·粉蜡笔手绘·手工纸卡片" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-112"><strong>112</strong> · 毛边横条色块·粉蜡笔手绘·手工纸卡片</a><br><sub>让一条不规整的纸面色块，托住一枚安静、带一点金光的小小记忆。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-113"><img src="./assets/roster/113.jpg" alt="XXD Panel 113 · 碎贝壳方块·像素网格拼贴·展厅选材板" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-113"><strong>113</strong> · 碎贝壳方块·像素网格拼贴·展厅选材板</a><br><sub>用不到两百块贝壳方片拼出照片的主体，让边缘慢慢散进留白里。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-114"><img src="./assets/roster/114.jpg" alt="XXD Panel 114 · 干涩蜡笔痕·手工撕纸拼贴·旅行剪贴本" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-114"><strong>114</strong> · 干涩蜡笔痕·手工撕纸拼贴·旅行剪贴本</a><br><sub>把照片重新画成一页带纸张呼吸感的粉彩手账涂鸦拼贴。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-115"><img src="./assets/roster/115.jpg" alt="XXD Panel 115 · 撕边彩纸条·粉彩手绘·手工礼物卡" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-115"><strong>115</strong> · 撕边彩纸条·粉彩手绘·手工礼物卡</a><br><sub>把照片的核心记忆，画成复古纸上一枚粉彩涂鸦小章印。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-116"><img src="./assets/roster/116.jpg" alt="XXD Panel 116 · 粉彩涂鸦·打字机排版·花束留言条" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-116"><strong>116</strong> · 粉彩涂鸦·打字机排版·花束留言条</a><br><sub>在一张很浅的纸上，用粗颗粒彩色蜡笔线留下照片清楚的轮廓。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-117"><img src="./assets/roster/117.jpg" alt="XXD Panel 117 · 斜字细线画·粉彩轻拼贴·书店棉纸袋" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-117"><strong>117</strong> · 斜字细线画·粉彩轻拼贴·书店棉纸袋</a><br><sub>抓住照片里的一个视觉锚点，用细线和淡彩重新安排一张留白很多的画。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-118"><img src="./assets/roster/118.jpg" alt="XXD Panel 118 · 灰铅一点彩·不对称构图·书店包书纸" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-118"><strong>118</strong> · 灰铅一点彩·不对称构图·书店包书纸</a><br><sub>留下照片里值得记住的关系，用铅笔和大片留白重新构图。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-119"><img src="./assets/roster/119.jpg" alt="XXD Panel 119 · 碎布拼静物·明线平针缝·亚麻抽绳袋" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-119"><strong>119</strong> · 碎布拼静物·明线平针缝·亚麻抽绳袋</a><br><sub>让少数几块布片和针迹，留下照片里最温暖的那一点记忆。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-120"><img src="./assets/roster/120.jpg" alt="XXD Panel 120 · 出头辅助线·建筑透视手绘·方案草图本" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-120"><strong>120</strong> · 出头辅助线·建筑透视手绘·方案草图本</a><br><sub>把照片里的空间记忆，变成一张留白充分的建筑概念草图。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-121"><img src="./assets/roster/121.jpg" alt="XXD Panel 121 · 粗蜡笔彩涂·图文错位排版·对折问候卡" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-121"><strong>121</strong> · 粗蜡笔彩涂·图文错位排版·对折问候卡</a><br><sub>把日常照片里的一点情绪，画成留白充足、图文搭配聪明的生活插画。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-122"><img src="./assets/roster/122.jpg" alt="XXD Panel 122 · 红笔斜写字·单色半色调·影印演出单" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-122"><strong>122</strong> · 红笔斜写字·单色半色调·影印演出单</a><br><sub>把照片的主体变成黑灰网点印出来的小图，旁边只留一行红色手写。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-123"><img src="./assets/roster/123.jpg" alt="XXD Panel 123 · 红蓝飞线·彩铅交叉排线·棉纸诗笺" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-123"><strong>123</strong> · 红蓝飞线·彩铅交叉排线·棉纸诗笺</a><br><sub>用红蓝两支彩铅和带棱角的线条，把照片主体重新画成一张小而有张力的手绘。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-124"><img src="./assets/roster/124.jpg" alt="XXD Panel 124 · 毛边粗麻片·贴布绣·一页绘本插画" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-124"><strong>124</strong> · 毛边粗麻片·贴布绣·一页绘本插画</a><br><sub>用几块大布片和几道针脚，把照片的主体拼成一张温暖的贴布小画。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-125"><img src="./assets/roster/125.jpg" alt="XXD Panel 125 · 歪斜手写字·油画棒干擦·桌上台历" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-125"><strong>125</strong> · 歪斜手写字·油画棒干擦·桌上台历</a><br><sub>用稚拙的蜡笔和油画棒，把照片的主体画成一枚带亮色点睛的绘本小图。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-126"><img src="./assets/roster/126.jpg" alt="XXD Panel 126 · 撕纸垫小物·非对称构图·枕边便笺" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-126"><strong>126</strong> · 撕纸垫小物·非对称构图·枕边便笺</a><br><sub>把照片缩成一枚邮戳大小的水彩撕纸拼贴，安放在大片手工纸留白里。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-127"><img src="./assets/roster/127.jpg" alt="XXD Panel 127 · 手撕照片块·混合媒介拼贴·装裱画芯" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-127"><strong>127</strong> · 手撕照片块·混合媒介拼贴·装裱画芯</a><br><sub>把照片做成一张像建筑师研究笔记的小型拼贴，带几条结构线和手写批注。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-128"><img src="./assets/roster/128.jpg" alt="XXD Panel 128 · 金边圆章·掐丝填釉·领口小胸针" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-128"><strong>128</strong> · 金边圆章·掐丝填釉·领口小胸针</a><br><sub>把照片压进一枚圆形珐琅纪念章，配几行优雅衬线字，像一张极简旅行海报。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-129"><img src="./assets/roster/129.jpg" alt="XXD Panel 129 · 晕边大彩圆·弥散色域·书房小斗方" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-129"><strong>129</strong> · 晕边大彩圆·弥散色域·书房小斗方</a><br><sub>把照片化成一个东方剪影符号，配一大块边缘柔化发光的纯色几何。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-130"><img src="./assets/roster/130.jpg" alt="XXD Panel 130 · 黑灰网点块·多边形切面·画廊丝网画" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-130"><strong>130</strong> · 黑灰网点块·多边形切面·画廊丝网画</a><br><sub>把照片的主体切成黑白灰的硬边几何块面，再插进一两块强调色。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-131"><img src="./assets/roster/131.jpg" alt="XXD Panel 131 · 粗黑圈边照·实拍剪贴·宿舍软木板" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-131"><strong>131</strong> · 粗黑圈边照·实拍剪贴·宿舍软木板</a><br><sub>把照片剪成一小簇碎片贴在白纸上，再随手画上黑框和几个涂鸦。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-132"><img src="./assets/roster/132.jpg" alt="XXD Panel 132 · 半页空白小景·钢笔淡彩·旅店晚安卡" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-132"><strong>132</strong> · 半页空白小景·钢笔淡彩·旅店晚安卡</a><br><sub>用带手抖的钢笔线和几笔暖色淡彩，把照片画成一张邮戳大小的城市速写。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-133"><img src="./assets/roster/133.jpg" alt="XXD Panel 133 · 淡彩交叠圆·点刻版画·香水试香卡" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-133"><strong>133</strong> · 淡彩交叠圆·点刻版画·香水试香卡</a><br><sub>用几层同色半透明形状层层套印照片主体，叠得越多颜色越深，再用细点刻出体积。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-134"><img src="./assets/roster/134.jpg" alt="XXD Panel 134 · 底边宽色带·粉彩干擦·祝福卡片" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-134"><strong>134</strong> · 底边宽色带·粉彩干擦·祝福卡片</a><br><sub>上方大片留白，中间一个小小的故事主体，底下一整片混色色块，像一页绘本。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-135"><img src="./assets/roster/135.jpg" alt="XXD Panel 135 · 干刷歪斜大字·限定专色·地下演出海报" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-135"><strong>135</strong> · 干刷歪斜大字·限定专色·地下演出海报</a><br><sub>用粗粝的手绘线、几种撞色专色和印刷颗粒，把照片做成一张街头小志海报。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-136"><img src="./assets/roster/136.jpg" alt="XXD Panel 136 · 零星暖色小物·布面丙烯·床头小挂画" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-136"><strong>136</strong> · 零星暖色小物·布面丙烯·床头小挂画</a><br><sub>把照片改写成一幅稚拙的超现实布面小画，留下一个荒诞又准确的画面关系。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-137"><img src="./assets/roster/137.jpg" alt="XXD Panel 137 · 滚筒飞白圆·蚀刻版画线描·画廊挂历" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-137"><strong>137</strong> · 滚筒飞白圆·蚀刻版画线描·画廊挂历</a><br><sub>用纤细的蚀刻线画出一个极小的主体，再叠上一两块粗粝的印刷色块。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-138"><img src="./assets/roster/138.jpg" alt="XXD Panel 138 · 白纸一抹色·纸本浅浮雕·茶饼棉纸" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-138"><strong>138</strong> · 白纸一抹色·纸本浅浮雕·茶饼棉纸</a><br><sub>用手工棉纸的褶皱、压凸和切层，把照片做成白纸上一枚小小的浅浮雕。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-139"><img src="./assets/roster/139.jpg" alt="XXD Panel 139 · 极细横竖线·绘图仪走笔·方格坐标纸" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-139"><strong>139</strong> · 极细横竖线·绘图仪走笔·方格坐标纸</a><br><sub>把照片编码成一小片极细的横竖线场，远看是抽象结构，近看才隐约认出原物。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-140"><img src="./assets/roster/140.jpg" alt="XXD Panel 140 · 毛边小彩团·油画棒干刷·糕点盒衬纸" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-140"><strong>140</strong> · 毛边小彩团·油画棒干刷·糕点盒衬纸</a><br><sub>把照片提炼成白纸中央一小块水粉油画棒画，像被珍藏的一段记忆。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-141"><img src="./assets/roster/141.jpg" alt="XXD Panel 141 · 微颤细黑线·局部淡彩点染·素白信封" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-141"><strong>141</strong> · 微颤细黑线·局部淡彩点染·素白信封</a><br><sub>用几根纤细、略带抖动的手绘线勾出照片的主体，周围几乎全是留白。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-142"><img src="./assets/roster/142.jpg" alt="XXD Panel 142 · 破框大字母·字体蒙版·展馆大垂幔" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-142"><strong>142</strong> · 破框大字母·字体蒙版·展馆大垂幔</a><br><sub>从照片里提炼一个词，把主体嵌进拉长延展的字形里，让字和图合成一体。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-143"><img src="./assets/roster/143.jpg" alt="XXD Panel 143 · 彩词叠轮廓·文字图形化·玻璃框画" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-143"><strong>143</strong> · 彩词叠轮廓·文字图形化·玻璃框画</a><br><sub>用从照片里提炼的文字拼出主体的轮廓和明暗，远看是图，近看全是字。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-144"><img src="./assets/roster/144.jpg" alt="XXD Panel 144 · 单色大圆·正负形反白·咖啡杯垫" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-144"><strong>144</strong> · 单色大圆·正负形反白·咖啡杯垫</a><br><sub>用细线描和一块几何色块重画照片主体，进入色块处反白，越出边框处变回线条。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-145"><img src="./assets/roster/145.jpg" alt="XXD Panel 145 · 斑驳衬线大字·雕版排线·老式酒标" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-145"><strong>145</strong> · 斑驳衬线大字·雕版排线·老式酒标</a><br><sub>用雕版式排线、点描和网点，把照片印成一幅几种专色套印的复古小景。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-146"><img src="./assets/roster/146.jpg" alt="XXD Panel 146 · 细密刻纹·限定色平涂·丝巾设计稿" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-146"><strong>146</strong> · 细密刻纹·限定色平涂·丝巾设计稿</a><br><sub>用精细刻线和几种明快平涂色，把照片主体画成丝巾印花般的博物学小图案。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-147"><img src="./assets/roster/147.jpg" alt="XXD Panel 147 · 海苔米饭画·食材材质置换·便利店便当" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-147"><strong>147</strong> · 海苔米饭画·食材材质置换·便利店便当</a><br><sub>把照片里的一切换成食材，装进一个透明便利店熟食盒，拍成俯视商品照。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-148"><img src="./assets/roster/148.jpg" alt="XXD Panel 148 · 撕边碎照·混合媒介拼贴·旅行剪贴簿" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-148"><strong>148</strong> · 撕边碎照·混合媒介拼贴·旅行剪贴簿</a><br><sub>用照片碎片、便签、胶带、票据和手写，把照片拼成一页留白很多的私人日记。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-149"><img src="./assets/roster/149.jpg" alt="XXD Panel 149 · 撕纸衬底块·蜡笔肌理平涂·插画手机壳" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-149"><strong>149</strong> · 撕纸衬底块·蜡笔肌理平涂·插画手机壳</a><br><sub>用带纸纹和粉蜡笔颗粒的大色块，像剪纸拼贴一样把照片主体重新拼出来。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-150"><img src="./assets/roster/150.jpg" alt="XXD Panel 150 · 粗纹纯色块·复古剪纸拼贴·精装随笔集" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-150"><strong>150</strong> · 粗纹纯色块·复古剪纸拼贴·精装随笔集</a><br><sub>用几张彩纸剪出的剪影和几何、有机形，把照片做成一幅中世纪现代风的剪纸小画。</sub></td>
  </tr>
</table>

</details>

<details>
<summary><strong>151–200</strong></summary>

<table>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-151"><img src="./assets/roster/151.jpg" alt="XXD Panel 151 · 鲜亮软色块·稚拙扁平手绘·热饮外带杯" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-151"><strong>151</strong> · 鲜亮软色块·稚拙扁平手绘·热饮外带杯</a><br><sub>用平涂色块和歪歪扭扭的手绘线，只画出照片里最有性格的那一部分。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-152"><img src="./assets/roster/152.jpg" alt="XXD Panel 152 · 纯色宽底条·手工剪纸拼贴·纸片小剧场" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-152"><strong>152</strong> · 纯色宽底条·手工剪纸拼贴·纸片小剧场</a><br><sub>把照片主体剪成几片纸，拼贴在一条横贯底部的纯色色带上。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-153"><img src="./assets/roster/153.jpg" alt="XXD Panel 153 · 绿墨星星短句·单色线描·方格拍纸簿" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-153"><strong>153</strong> · 绿墨星星短句·单色线描·方格拍纸簿</a><br><sub>像用一支绿色水笔在方格纸上随手画下照片里的主角。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-154"><img src="./assets/roster/154.jpg" alt="XXD Panel 154 · 方格小景物·有限色板像素·游戏结局幕" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-154"><strong>154</strong> · 方格小景物·有限色板像素·游戏结局幕</a><br><sub>把照片主角做成一枚 16-bit 风格的复古像素小图，留出大片空白。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-155"><img src="./assets/roster/155.jpg" alt="XXD Panel 155 · 漂浮的街角·钢笔淡彩·建筑方案图" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-155"><strong>155</strong> · 漂浮的街角·钢笔淡彩·建筑方案图</a><br><sub>把照片画成一张一点透视的钢笔线稿，再轻轻铺一层极淡的水彩。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-156"><img src="./assets/roster/156.jpg" alt="XXD Panel 156 · 双色粗墨块·错版套印·诗集封底" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-156"><strong>156</strong> · 双色粗墨块·错版套印·诗集封底</a><br><sub>只用两种油墨，把照片主角印成一张带点套印错位的 Risograph 风小插画。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-157"><img src="./assets/roster/157.jpg" alt="XXD Panel 157 · 斑驳残墨·金石传拓·碑帖单张" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-157"><strong>157</strong> · 斑驳残墨·金石传拓·碑帖单张</a><br><sub>把照片主角变成一张古代石刻拓片，墨色斑驳残缺，安静地落在大片纸面上。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-158"><img src="./assets/roster/158.jpg" alt="XXD Panel 158 · 半截铅笔稿·综合材料拼贴·画室草稿袋" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-158"><strong>158</strong> · 半截铅笔稿·综合材料拼贴·画室草稿袋</a><br><sub>用撕下的书页、报纸碎片和松散铅笔线，把照片主角拼成一小幅纸本作品。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-159"><img src="./assets/roster/159.jpg" alt="XXD Panel 159 · 符号拼的剪影·位图栅格化·老式传真纸" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-159"><strong>159</strong> · 符号拼的剪影·位图栅格化·老式传真纸</a><br><sub>用字符、点阵和网点重新拼出照片主角，再配一个和图像咬在一起的位图标题。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-160"><img src="./assets/roster/160.jpg" alt="XXD Panel 160 · 断续细墨线·透明水彩·旅行速写本" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-160"><strong>160</strong> · 断续细墨线·透明水彩·旅行速写本</a><br><sub>用松散的速写墨线和几笔透明水彩，把照片主角画成一小幅钢笔淡彩。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-161"><img src="./assets/roster/161.jpg" alt="XXD Panel 161 · 毛边水彩块·越界构图·画室色稿" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-161"><strong>161</strong> · 毛边水彩块·越界构图·画室色稿</a><br><sub>在白纸中间刷一块手工色场当小画布，主角住在里面，又有一点探出边外。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-162"><img src="./assets/roster/162.jpg" alt="XXD Panel 162 · 宽白边纸片·油画棒平涂·手工小纸偶" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-162"><strong>162</strong> · 宽白边纸片·油画棒平涂·手工小纸偶</a><br><sub>把照片主角画成蜡笔质感的童趣绘本小图，背后垫一块手剪的白纸。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-163"><img src="./assets/roster/163.jpg" alt="XXD Panel 163 · 方寸小剪影·扁平色块概括·棉布防尘袋" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-163"><strong>163</strong> · 方寸小剪影·扁平色块概括·棉布防尘袋</a><br><sub>用几块干净的纯色色块，把照片主角压成一枚放在正中央的小图章。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-164"><img src="./assets/roster/164.jpg" alt="XXD Panel 164 · 淡墨浮山·建筑制图线描·造园手卷" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-164"><strong>164</strong> · 淡墨浮山·建筑制图线描·造园手卷</a><br><sub>把照片化成一幅淡墨山水里的微缩建筑小景，线条像建筑师的手稿，只点一点橙色。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-165"><img src="./assets/roster/165.jpg" alt="XXD Panel 165 · 正中竖裂缝·几何色块拼贴·开窗纸艺匣" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-165"><strong>165</strong> · 正中竖裂缝·几何色块拼贴·开窗纸艺匣</a><br><sub>在一张浅色纸正中撕开一道裂缝，照片主角用几何色块从缝里露出来。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-166"><img src="./assets/roster/166.jpg" alt="XXD Panel 166 · 米白切面方台·等距轴测视角·建筑沙盘" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-166"><strong>166</strong> · 米白切面方台·等距轴测视角·建筑沙盘</a><br><sub>把照片主角做成一座等距视角的微缩模型，层层浮起，像一块低浮雕。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-167"><img src="./assets/roster/167.jpg" alt="XXD Panel 167 · 彩墨卷浪·厚油墨浮雕·手工贺卡" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-167"><strong>167</strong> · 彩墨卷浪·厚油墨浮雕·手工贺卡</a><br><sub>让照片主角落在一道居中的抽象波浪上，整张像厚厚的油墨压印出来的浮雕。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-168"><img src="./assets/roster/168.jpg" alt="XXD Panel 168 · 毛边彩刷方块·负形画法·水彩小画片" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-168"><strong>168</strong> · 毛边彩刷方块·负形画法·水彩小画片</a><br><sub>在白纸上层层刷出一块暖色色场，照片主角是刷色时特意留下的那片纸白。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-169"><img src="./assets/roster/169.jpg" alt="XXD Panel 169 · 炭线小景致·轻薄水彩点染·章节尾花" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-169"><strong>169</strong> · 炭线小景致·轻薄水彩点染·章节尾花</a><br><sub>用松动的炭黑墨线和几笔赭黄淡彩，把照片主角画成一小幅孤立插图，画到重点就停笔。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-170"><img src="./assets/roster/170.jpg" alt="XXD Panel 170 · 炭黑锈红孤影·油画棒干擦·刊物补白图" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-170"><strong>170</strong> · 炭黑锈红孤影·油画棒干擦·刊物补白图</a><br><sub>只用炭黑和一点锈红，几笔粗粝的蜡笔就把照片主角画成一枚极小的插图。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-171"><img src="./assets/roster/171.jpg" alt="XXD Panel 171 · 细灰竖线·散点孤岛构图·茶室挂轴" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-171"><strong>171</strong> · 细灰竖线·散点孤岛构图·茶室挂轴</a><br><sub>在大片暖白里立几根细淡的竖线，照片里的人和物变成零星散开的小岛。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-172"><img src="./assets/roster/172.jpg" alt="XXD Panel 172 · 淡彩大圆·半透明叠层·画廊请柬" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-172"><strong>172</strong> · 淡彩大圆·半透明叠层·画廊请柬</a><br><sub>照片主角小小地放在正中央，身后浮着几块淡淡的半透明几何色片。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-173"><img src="./assets/roster/173.jpg" alt="XXD Panel 173 · 暖白小纸景·负空间排版·月台公益广告" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-173"><strong>173</strong> · 暖白小纸景·负空间排版·月台公益广告</a><br><sub>把照片压成一小块由旧书页和文字搭成的纸上微景，悬在大片暖白里。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-174"><img src="./assets/roster/174.jpg" alt="XXD Panel 174 · 白边小贴片·粗笔粉蜡拼贴·旅行纪念册" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-174"><strong>174</strong> · 白边小贴片·粗笔粉蜡拼贴·旅行纪念册</a><br><sub>把照片主角拆成一枚枚粗笔手绘贴纸，再在画面中心聚成一个整体。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-175"><img src="./assets/roster/175.jpg" alt="XXD Panel 175 · 琥珀光小景·多层浅浮雕·纸艺壁饰" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-175"><strong>175</strong> · 琥珀光小景·多层浅浮雕·纸艺壁饰</a><br><sub>把照片做成一小件层叠的象牙色纸雕，纸层之间透出暖暖的琥珀光。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-176"><img src="./assets/roster/176.jpg" alt="XXD Panel 176 · 细金线套环·工笔线描·彩绘怀表盘" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-176"><strong>176</strong> · 细金线套环·工笔线描·彩绘怀表盘</a><br><sub>让照片主角坐镇一座工笔细线画成的精密阵盘中心，层层浮起，越往外越疏。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-177"><img src="./assets/roster/177.jpg" alt="XXD Panel 177 · 蓝绿花枝圆景·套色版画·旅途书签" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-177"><strong>177</strong> · 蓝绿花枝圆景·套色版画·旅途书签</a><br><sub>把照片的核心压进一座小小的异形版画岛，用墨藏青、灰橄榄绿和一点朱砂橙刻出来。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-178"><img src="./assets/roster/178.jpg" alt="XXD Panel 178 · 苔绿小记号·稚拙线描·随手便签" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-178"><strong>178</strong> · 苔绿小记号·稚拙线描·随手便签</a><br><sub>把照片压成一枚用旧墨水随手画下的小记号，像旧手账角落里的一笔。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-179"><img src="./assets/roster/179.jpg" alt="XXD Panel 179 · 波浪纸带·微缩拼贴·诗选别册" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-179"><strong>179</strong> · 波浪纸带·微缩拼贴·诗选别册</a><br><sub>把照片的核心做成几件微缩展品，疏疏地摆在一条漂浮的象牙色丝带上。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-180"><img src="./assets/roster/180.jpg" alt="XXD Panel 180 · 双圈褪色圆·木刻套色盖印·旅行纪念戳" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-180"><strong>180</strong> · 双圈褪色圆·木刻套色盖印·旅行纪念戳</a><br><sub>把照片主角和一两个环境线索刻成一枚圆形复古纪念章，盖在泛旧的象牙纸上。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-181"><img src="./assets/roster/181.jpg" alt="XXD Panel 181 · 墨线配朱印·彩墨写意·素纸折扇" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-181"><strong>181</strong> · 墨线配朱印·彩墨写意·素纸折扇</a><br><sub>以墨为骨、淡彩为辅，把照片画成一小幅留白很多的文人画小品。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-182"><img src="./assets/roster/182.jpg" alt="XXD Panel 182 · 方格像素画·无抗锯齿·白边幻灯片" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-182"><strong>182</strong> · 方格像素画·无抗锯齿·白边幻灯片</a><br><sub>把照片主体压缩成一枚硬边方块像素小图，安静地放在大片留白里。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-183"><img src="./assets/roster/183.jpg" alt="XXD Panel 183 · 松针绿小景·角隅构图·酒店房卡套" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-183"><strong>183</strong> · 松针绿小景·角隅构图·酒店房卡套</a><br><sub>把照片主体概括成角落里的一小组自然图形，奶油底上用深绿压住一角。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-184"><img src="./assets/roster/184.jpg" alt="XXD Panel 184 · 木窗台静物·墨线淡彩·旅行藏书票" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-184"><strong>184</strong> · 木窗台静物·墨线淡彩·旅行藏书票</a><br><sub>把照片里的生活细节装进一个方形小场景，用松动线稿和彩铅水彩画出来。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-185"><img src="./assets/roster/185.jpg" alt="XXD Panel 185 · 一抹浅冰蓝·负空间构图·散文单行本" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-185"><strong>185</strong> · 一抹浅冰蓝·负空间构图·散文单行本</a><br><sub>把照片主体画成一枚小小的黑白手绘贴纸图形，只点一处浅色。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-186"><img src="./assets/roster/186.jpg" alt="XXD Panel 186 · 九格小片段·扁平色块重画·展厅组画" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-186"><strong>186</strong> · 九格小片段·扁平色块重画·展厅组画</a><br><sub>把照片拆成九个记忆片段，用柔和的扁平几何色块排成一个九宫格。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-187"><img src="./assets/roster/187.jpg" alt="XXD Panel 187 · 旧纸粗大字·摄影切片拼贴·档案资料袋" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-187"><strong>187</strong> · 旧纸粗大字·摄影切片拼贴·档案资料袋</a><br><sub>把照片主体做成摄影切片加制图线稿的档案拼贴，背后压一组超大字体。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-188"><img src="./assets/roster/188.jpg" alt="XXD Panel 188 · 浅沙金大字·微主体构图·博物馆门票" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-188"><strong>188</strong> · 浅沙金大字·微主体构图·博物馆门票</a><br><sub>把照片主体缩成一枚小小的建筑标本，放在旧纸色留白里，配沙金色标题。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-189"><img src="./assets/roster/189.jpg" alt="XXD Panel 189 · 双线窄侧栏·专色套印·旧铁盒标贴" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-189"><strong>189</strong> · 双线窄侧栏·专色套印·旧铁盒标贴</a><br><sub>把照片画成旧火柴盒标签里的一幅小插图，外有双层边框和一条窄侧栏。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-190"><img src="./assets/roster/190.jpg" alt="XXD Panel 190 · 散边淡彩画·干粉彩擦蹭·画室习作" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-190"><strong>190</strong> · 散边淡彩画·干粉彩擦蹭·画室习作</a><br><sub>把照片画成一幅小小的朴拙粉彩小品，冷灰调为主，只点一点暖色。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-191"><img src="./assets/roster/191.jpg" alt="XXD Panel 191 · 毛边小方画·色粉干擦叠色·海边手信" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-191"><strong>191</strong> · 毛边小方画·色粉干擦叠色·海边手信</a><br><sub>把照片画进一块边缘毛化的小矩形粉彩色域，让它悬浮在大片留白里。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-192"><img src="./assets/roster/192.jpg" alt="XXD Panel 192 · 牛皮纸人影·双色丝网印·民谣歌词本" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-192"><strong>192</strong> · 牛皮纸人影·双色丝网印·民谣歌词本</a><br><sub>把照片压成一枚剪影色块小图形，用二到四种复古限色印在纸上。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-193"><img src="./assets/roster/193.jpg" alt="XXD Panel 193 · 灰蓝横带小景·水彩干笔飞白·影展场刊" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-193"><strong>193</strong> · 灰蓝横带小景·水彩干笔飞白·影展场刊</a><br><sub>把照片画成一组放在浅色低基座上的灰调水彩小形体，四周留出大片纸面。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-194"><img src="./assets/roster/194.jpg" alt="XXD Panel 194 · 方形厚边切块·等轴测视角·微缩八音盒" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-194"><strong>194</strong> · 方形厚边切块·等轴测视角·微缩八音盒</a><br><sub>把照片主体做成从一块平面基座上长出来的等轴测体块模型，配色明亮。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-195"><img src="./assets/roster/195.jpg" alt="XXD Panel 195 · 人影嵌风景·局部留色·私人影集" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-195"><strong>195</strong> · 人影嵌风景·局部留色·私人影集</a><br><sub>把照片重新剪辑成一段黑白暖灰的档案影像蒙太奇，只留一抹原图里的亮色。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-196"><img src="./assets/roster/196.jpg" alt="XXD Panel 196 · 拖浅影的小人·鸟瞰视角·唱片封套" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-196"><strong>196</strong> · 拖浅影的小人·鸟瞰视角·唱片封套</a><br><sub>把照片里的人从正上方看下去，画成由圆形和胶囊形组成的扁平几何人物。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-197"><img src="./assets/roster/197.jpg" alt="XXD Panel 197 · 彩绘圆鸟笼·民艺扁平手绘·桌面雪景球" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-197"><strong>197</strong> · 彩绘圆鸟笼·民艺扁平手绘·桌面雪景球</a><br><sub>把照片的主题装进一只笼子里，用扁平温暖的新民艺手绘画成一个小世界。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-198"><img src="./assets/roster/198.jpg" alt="XXD Panel 198 · 云端浮小物·半调网点·童话剧幕布" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-198"><strong>198</strong> · 云端浮小物·半调网点·童话剧幕布</a><br><sub>把照片主体画成漂浮失重的概念时装插画，用拼贴、网点和限定色印出来。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-199"><img src="./assets/roster/199.jpg" alt="XXD Panel 199 · 清亮大色块·半调网点·创意市集海报" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-199"><strong>199</strong> · 清亮大色块·半调网点·创意市集海报</a><br><sub>把照片主体缩成几枚漂浮的小尺度时装插画形象，放在大片明亮的暖白里。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-200"><img src="./assets/roster/200.jpg" alt="XXD Panel 200 · 雾蓝细线稿·负空间构图·手写便签" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-200"><strong>200</strong> · 雾蓝细线稿·负空间构图·手写便签</a><br><sub>只用一种蓝灰色松弛线条，把照片画成一个带草图痕迹的小小线描。</sub></td>
  </tr>
</table>

</details>

<details>
<summary><strong>201–250</strong></summary>

<table>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-201"><img src="./assets/roster/201.jpg" alt="XXD Panel 201 · 陶泥小底座·手作微缩造景·案头小摆件" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-201"><strong>201</strong> · 陶泥小底座·手作微缩造景·案头小摆件</a><br><sub>把照片主体做成一件奶油色系的手作微缩摆件，安静地放在大片留白里。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-202"><img src="./assets/roster/202.jpg" alt="XXD Panel 202 · 一笔水彩带·辅助线构图·露营邀请函" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-202"><strong>202</strong> · 一笔水彩带·辅助线构图·露营邀请函</a><br><sub>先从照片里提炼几条结构主线，再把主体画成挂在线上的蓝灰几何线图。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-203"><img src="./assets/roster/203.jpg" alt="XXD Panel 203 · 毛边颜料团·刮刀厚涂·写生小画板" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-203"><strong>203</strong> · 毛边颜料团·刮刀厚涂·写生小画板</a><br><sub>把照片画成一枚厚涂油画小景，落在大片留白里，像一张艺术明信片。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-204"><img src="./assets/roster/204.jpg" alt="XXD Panel 204 · 粉雾小残影·柔焦光晕扩散·雾面硫酸纸" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-204"><strong>204</strong> · 粉雾小残影·柔焦光晕扩散·雾面硫酸纸</a><br><sub>把照片主体化成一小块柔焦的光影和模糊剪影，像一段被光留下的记忆。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-205"><img src="./assets/roster/205.jpg" alt="XXD Panel 205 · 云朵边照片·手绘线稿叠加·生活季刊" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-205"><strong>205</strong> · 云朵边照片·手绘线稿叠加·生活季刊</a><br><sub>把照片裁成一块圆润的有机形，叠上纤细的手绘线稿，配暖调和一点陶土橘。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-206"><img src="./assets/roster/206.jpg" alt="XXD Panel 206 · 浅蓝剪纸景·卡纸浅浮雕·旅行影集封面" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-206"><strong>206</strong> · 浅蓝剪纸景·卡纸浅浮雕·旅行影集封面</a><br><sub>把照片主体做成一层层纸片叠成的浅浮雕小景，用柔和的纸色和大片留白。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-207"><img src="./assets/roster/207.jpg" alt="XXD Panel 207 · 雾蓝毛边照·混合媒介拼贴·纸面相册" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-207"><strong>207</strong> · 雾蓝毛边照·混合媒介拼贴·纸面相册</a><br><sub>把照片做成居中的一小块照片加线稿拼贴，像浅蓝白底上的一页杂志插页。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-208"><img src="./assets/roster/208.jpg" alt="XXD Panel 208 · 蓝粉小色块·正负形重构·画展请柬" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-208"><strong>208</strong> · 蓝粉小色块·正负形重构·画展请柬</a><br><sub>把照片提炼成一小团蓝粉色块和黑色线纹组成的现代主义抽象图形。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-209"><img src="./assets/roster/209.jpg" alt="XXD Panel 209 · 折痕纸方框·局部裁切·画廊月讯" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-209"><strong>209</strong> · 折痕纸方框·局部裁切·画廊月讯</a><br><sub>把照片压成纸面上的一小块图像，配几行档案式小字，像一页被认真保存的摄影书。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-210"><img src="./assets/roster/210.jpg" alt="XXD Panel 210 · 一角缩微实景·照片拼贴·航空信笺" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-210"><strong>210</strong> · 一角缩微实景·照片拼贴·航空信笺</a><br><sub>把照片主体缩成一小块摄影拼贴，配上冷蓝色的手绘线条、小气泡和符号。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-211"><img src="./assets/roster/211.jpg" alt="XXD Panel 211 · 清亮色块风景·扁平图形概括·旅行指南" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-211"><strong>211</strong> · 清亮色块风景·扁平图形概括·旅行指南</a><br><sub>把照片压成一枚几何色块小图形，颜色按主体的身份、材质或季节来选。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-212"><img src="./assets/roster/212.jpg" alt="XXD Panel 212 · 纯白小雕塑·建筑体块归纳·美术馆展板" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-212"><strong>212</strong> · 纯白小雕塑·建筑体块归纳·美术馆展板</a><br><sub>把照片主体收成一件悬在大片空白里的小型白色概念模型。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-213"><img src="./assets/roster/213.jpg" alt="XXD Panel 213 · 靛蓝小景·大面积负空间·老茶罐贴纸" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-213"><strong>213</strong> · 靛蓝小景·大面积负空间·老茶罐贴纸</a><br><sub>把照片里的情绪和关系，收成暖旧纸上一枚冷色单线的诗意小品。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-214"><img src="./assets/roster/214.jpg" alt="XXD Panel 214 · 彩块小岛·干粉彩铺色·白瓷点心盘" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-214"><strong>214</strong> · 彩块小岛·干粉彩铺色·白瓷点心盘</a><br><sub>把照片收成大片白纸上一小块保留真实颜色的粗糙剪纸小插图。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-215"><img src="./assets/roster/215.jpg" alt="XXD Panel 215 · 浮空灰白块·轴测图解·设计课讲义" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-215"><strong>215</strong> · 浮空灰白块·轴测图解·设计课讲义</a><br><sub>把照片主体画成一枚白灰色的精密轴测图解小品，只点一处赭黄。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-216"><img src="./assets/roster/216.jpg" alt="XXD Panel 216 · 偏角单色印块·超大负空间·胶片冲印袋" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-216"><strong>216</strong> · 偏角单色印块·超大负空间·胶片冲印袋</a><br><sub>把照片压成一大片暖色纸面上一个极小的单色印刷图像块。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-217"><img src="./assets/roster/217.jpg" alt="XXD Panel 217 · 白边抠图·混合媒介拼贴·青旅照片墙" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-217"><strong>217</strong> · 白边抠图·混合媒介拼贴·青旅照片墙</a><br><sub>把照片主体抠出来，配上手绘涂鸦和纸片，拼成一张明快的杂志拼贴。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-218"><img src="./assets/roster/218.jpg" alt="XXD Panel 218 · 起毛小彩景·手工羊毛毡·午睡小盖毯" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-218"><strong>218</strong> · 起毛小彩景·手工羊毛毡·午睡小盖毯</a><br><sub>把照片概括成一小幅极简绘本画，再用柔软的手工羊毛毡做出来。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-219"><img src="./assets/roster/219.jpg" alt="XXD Panel 219 · 一抹鲜色速写·彩铅点染·英文短句卡" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-219"><strong>219</strong> · 一抹鲜色速写·彩铅点染·英文短句卡</a><br><sub>把照片画成一页旅行手帐里的黑色速写，只用彩铅点几处颜色。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-220"><img src="./assets/roster/220.jpg" alt="XXD Panel 220 · 彩蜡简笔画·局部点染·帆布手提袋" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-220"><strong>220</strong> · 彩蜡简笔画·局部点染·帆布手提袋</a><br><sub>把照片画成一枚圆润松散、只在局部点色的可爱手绘涂鸦。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-221"><img src="./assets/roster/221.jpg" alt="XXD Panel 221 · 斑驳掉墨轮廓·木刻版画·文人花笺" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-221"><strong>221</strong> · 斑驳掉墨轮廓·木刻版画·文人花笺</a><br><sub>把照片收成一枚章印般的小型新中式专色版画，四周是大片东方留白。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-222"><img src="./assets/roster/222.jpg" alt="XXD Panel 222 · 亮橙大字块·功能分色·艺术节徽章" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-222"><strong>222</strong> · 亮橙大字块·功能分色·艺术节徽章</a><br><sub>把照片主体变成一座由文字和几何块搭起来的小型彩色地标。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-223"><img src="./assets/roster/223.jpg" alt="XXD Panel 223 · 拆散的黑墨件·木刻版画·博物图鉴" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-223"><strong>223</strong> · 拆散的黑墨件·木刻版画·博物图鉴</a><br><sub>把照片拆成一组互不相连的小型雕版图形，像旧图鉴里的一页插图。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-224"><img src="./assets/roster/224.jpg" alt="XXD Panel 224 · 碎瓷拼的主角·露胎留缝·红印小笺" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-224"><strong>224</strong> · 碎瓷拼的主角·露胎留缝·红印小笺</a><br><sub>用中国瓷器碎片把照片主体重新拼起来，留着缺口、裂纹和大片瓷白。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-225"><img src="./assets/roster/225.jpg" alt="XXD Panel 225 · 便签与回形针·混合媒介拼贴·灵感板" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-225"><strong>225</strong> · 便签与回形针·混合媒介拼贴·灵感板</a><br><sub>用便签、回形针、胶带和纸片，把照片重新写成一页视觉日记。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-226"><img src="./assets/roster/226.jpg" alt="XXD Panel 226 · 焦黄烤边饼·糖霜浅浮雕·烘焙伴手礼" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-226"><strong>226</strong> · 焦黄烤边饼·糖霜浅浮雕·烘焙伴手礼</a><br><sub>把照片里的主体和场景，一起做成一枚哑光、圆润的糖霜曲奇小浮雕。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-227"><img src="./assets/roster/227.jpg" alt="XXD Panel 227 · 彩线厚锁边·满针填充绣·科考任务章" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-227"><strong>227</strong> · 彩线厚锁边·满针填充绣·科考任务章</a><br><sub>把照片压缩成一枚带锁边、缎面绣字和简短编号的机绣任务章。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-228"><img src="./assets/roster/228.jpg" alt="XXD Panel 228 · 毛边小物件·剪纸拼贴·市集小版画" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-228"><strong>228</strong> · 毛边小物件·剪纸拼贴·市集小版画</a><br><sub>把照片重做成一件独立书店里能见到的手作纸品：稚拙剪纸、少量专色。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-229"><img src="./assets/roster/229.jpg" alt="XXD Panel 229 · 粉彩小静物·干刷水粉·烘焙油纸" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-229"><strong>229</strong> · 粉彩小静物·干刷水粉·烘焙油纸</a><br><sub>把照片的灵魂收成一小块圆润、粉彩、安静怀旧的新民艺插画。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-230"><img src="./assets/roster/230.jpg" alt="XXD Panel 230 · 单色密横线·图地反转·公益倡议书" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-230"><strong>230</strong> · 单色密横线·图地反转·公益倡议书</a><br><sub>用密集的手绘短线把主体留成一块巨大的白色负形，旁边只站着一个极小的小人。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-231"><img src="./assets/roster/231.jpg" alt="XXD Panel 231 · 歪斜英文短句·彩铅平涂·文具小垫板" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-231"><strong>231</strong> · 歪斜英文短句·彩铅平涂·文具小垫板</a><br><sub>把照片收成一小块松动的彩色手绘：摇晃描边、马克笔和彩铅，四周大量留白。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-232"><img src="./assets/roster/232.jpg" alt="XXD Panel 232 · 鼠尾草绿山坡·丝网套色印刷·口袋书封" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-232"><strong>232</strong> · 鼠尾草绿山坡·丝网套色印刷·口袋书封</a><br><sub>把照片压成一层层安静展开的横向色带风景，人物只是极小的标点。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-233"><img src="./assets/roster/233.jpg" alt="XXD Panel 233 · 彩线小浮雕·手工簇绒·墙面挂毯" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-233"><strong>233</strong> · 彩线小浮雕·手工簇绒·墙面挂毯</a><br><sub>把照片重做成几小块亮色圈绒纱线壁饰，散落在浅色纯底上。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-234"><img src="./assets/roster/234.jpg" alt="XXD Panel 234 · 明快平涂色块·非对称网格·设计提案板" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-234"><strong>234</strong> · 明快平涂色块·非对称网格·设计提案板</a><br><sub>把照片收成一张年轻的数字编辑主视觉：纯色块、圆角模块、细线和大留白。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-235"><img src="./assets/roster/235.jpg" alt="XXD Panel 235 · 薄荷蕾丝白盘·像素点绘·料理菜单" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-235"><strong>235</strong> · 薄荷蕾丝白盘·像素点绘·料理菜单</a><br><sub>把照片收成一枚薄荷色梦境里的像素料理徽章：中心清楚，四周淡进白色。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-236"><img src="./assets/roster/236.jpg" alt="XXD Panel 236 · 黑灰几何块·负形切割·场馆导视标" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-236"><strong>236</strong> · 黑灰几何块·负形切割·场馆导视标</a><br><sub>把照片压成正中一枚极小的黑白几何符号，四周是一整片不中断的白。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-237"><img src="./assets/roster/237.jpg" alt="XXD Panel 237 · 蓝绿泡泡涂鸦·白边模切·千禧大头贴" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-237"><strong>237</strong> · 蓝绿泡泡涂鸦·白边模切·千禧大头贴</a><br><sub>把同一主体拆成几张白边贴纸，散落在一页淡灰紫的 neo-Y2K 小志上。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-238"><img src="./assets/roster/238.jpg" alt="XXD Panel 238 · 炭黑小缩影·稚拙水粉·绘本封底画" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-238"><strong>238</strong> · 炭黑小缩影·稚拙水粉·绘本封底画</a><br><sub>把照片收成一个微小、脆弱、略带黑暗的水粉绘本形象，四周几乎全是空白。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-239"><img src="./assets/roster/239.jpg" alt="XXD Panel 239 · 肥厚粗圆字·孔版套印·社团传单" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-239"><strong>239</strong> · 肥厚粗圆字·孔版套印·社团传单</a><br><sub>把照片做成一张专色孔版实验海报：大字当图形，网点、错版、暖白纸。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-240"><img src="./assets/roster/240.jpg" alt="XXD Panel 240 · 偏角蜡笔涂鸦·主动停笔·毛边日记纸" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-240"><strong>240</strong> · 偏角蜡笔涂鸦·主动停笔·毛边日记纸</a><br><sub>把照片收成一页没画完的蜡笔视觉日记：小主体、暖土色、大量空白。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-241"><img src="./assets/roster/241.jpg" alt="XXD Panel 241 · 黑白残影·手绘细线补缺·残件修复簿" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-241"><strong>241</strong> · 黑白残影·手绘细线补缺·残件修复簿</a><br><sub>把主体做成一页诗意标本：一部分是精密黑白照片，缺口是空白里的脆弱手绘轮廓。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-242"><img src="./assets/roster/242.jpg" alt="XXD Panel 242 · 墨绿底亮色块·油画棒叠涂·门口小黑板" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-242"><strong>242</strong> · 墨绿底亮色块·油画棒叠涂·门口小黑板</a><br><sub>把照片里的普通对象画成一枚居中的稚拙护符，深色哑光底上一块糖果色剪影。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-243"><img src="./assets/roster/243.jpg" alt="XXD Panel 243 · 蓝圆珠笔·交叉排线·横线作业本" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-243"><strong>243</strong> · 蓝圆珠笔·交叉排线·横线作业本</a><br><sub>把照片画成一页蓝色圆珠笔横线笔记，排线有疏有密，画的过程都留着。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-244"><img src="./assets/roster/244.jpg" alt="XXD Panel 244 · 飘散的细墨线·水彩晕染·手写信笺" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-244"><strong>244</strong> · 飘散的细墨线·水彩晕染·手写信笺</a><br><sub>把照片收成私人笔记本里随手的一笔：小小的主体、断续墨线、几处薄水彩。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-245"><img src="./assets/roster/245.jpg" alt="XXD Panel 245 · 哑光粉彩色块·水粉干刷·童书画片" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-245"><strong>245</strong> · 哑光粉彩色块·水粉干刷·童书画片</a><br><sub>把照片收成一页安静的记忆：圆润简化的小主体，四周是大片白纸。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-246"><img src="./assets/roster/246.jpg" alt="XXD Panel 246 · 大色圆压底·构成主义拼贴·展览招贴" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-246"><strong>246</strong> · 大色圆压底·构成主义拼贴·展览招贴</a><br><sub>把照片里的一个主体收成几何色块、结构线和大片留白组成的观念海报。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-247"><img src="./assets/roster/247.jpg" alt="XXD Panel 247 · 绒纸淡彩画·偏心小品构图·童书环衬" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-247"><strong>247</strong> · 绒纸淡彩画·偏心小品构图·童书环衬</a><br><sub>把照片里的一个形象收成彩铅水彩的童书小品，四周是大片留白。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-248"><img src="./assets/roster/248.jpg" alt="XXD Panel 248 · 晕边水彩·轻墨线稿·越洋邮简" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-248"><strong>248</strong> · 晕边水彩·轻墨线稿·越洋邮简</a><br><sub>不画照片里的全部，只画看过之后留下的印象：轻墨和淡水彩的一页旅行手记。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-249"><img src="./assets/roster/249.jpg" alt="XXD Panel 249 · 柔雾淡彩景·像素抖动·复古电脑屏保" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-249"><strong>249</strong> · 柔雾淡彩景·像素抖动·复古电脑屏保</a><br><sub>把照片里的一个瞬间压成复古游戏世界里安静的一格：低分辨率、柔和色块、大片留白。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-250"><img src="./assets/roster/250.jpg" alt="XXD Panel 250 · 晴蓝与暖日·几何平涂·地产楼书" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-250"><strong>250</strong> · 晴蓝与暖日·几何平涂·地产楼书</a><br><sub>把照片里的场景收成抽象建筑轮廓、几何色块和安静的留白。</sub></td>
  </tr>
</table>

</details>

<details>
<summary><strong>251–300</strong></summary>

<table>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-251"><img src="./assets/roster/251.jpg" alt="XXD Panel 251 · 白缝彩方格·数字马赛克·物种卷宗" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-251"><strong>251</strong> · 白缝彩方格·数字马赛克·物种卷宗</a><br><sub>把照片主体压成网格上的像素生命符号，像一件被未来保存下来的自然标本。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-252"><img src="./assets/roster/252.jpg" alt="XXD Panel 252 · 粉腮小笑脸·拟人化手绘·文具盒内盖" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-252"><strong>252</strong> · 粉腮小笑脸·拟人化手绘·文具盒内盖</a><br><sub>把照片里的主体收成一枚圆润柔软的手帐小贴纸，四周是安静的留白。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-253"><img src="./assets/roster/253.jpg" alt="XXD Panel 253 · 柔彩大圆底·几何扁平化·品牌理念墙" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-253"><strong>253</strong> · 柔彩大圆底·几何扁平化·品牌理念墙</a><br><sub>把照片的主题压成一个纯净色块的扁平符号，像一把有故事的视觉钥匙。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-254"><img src="./assets/roster/254.jpg" alt="XXD Panel 254 · 青灰方片·几何解构·建筑分析图" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-254"><strong>254</strong> · 青灰方片·几何解构·建筑分析图</a><br><sub>把照片主体拆成半透明的几何切片，悬在一大片空白里。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-255"><img src="./assets/roster/255.jpg" alt="XXD Panel 255 · 锯齿白边·彩铅手绘·旅行邮票" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-255"><strong>255</strong> · 锯齿白边·彩铅手绘·旅行邮票</a><br><sub>把照片里的瞬间封进一枚小小的旅行纪念邮票，四周是大片空白纸面。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-256"><img src="./assets/roster/256.jpg" alt="XXD Panel 256 · 单件素静物·手工贴金箔·民艺展请柬" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-256"><strong>256</strong> · 单件素静物·手工贴金箔·民艺展请柬</a><br><sub>把照片收成一幅居中的稚拙民艺小画：一个主体、一种情绪、一点金箔。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-257"><img src="./assets/roster/257.jpg" alt="XXD Panel 257 · 断续细线轮廓·极端负空间·和室纸屏风" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-257"><strong>257</strong> · 断续细线轮廓·极端负空间·和室纸屏风</a><br><sub>把照片主体收成一根极细、不完全规则的单线，悬在大片留白里。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-258"><img src="./assets/roster/258.jpg" alt="XXD Panel 258 · 半融奶油团·负空间构图·香皂礼盒" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-258"><strong>258</strong> · 半融奶油团·负空间构图·香皂礼盒</a><br><sub>把照片主体重新捏成一件极小的柔软奶油雕塑，浮在奶油色的空旷空间里。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-259"><img src="./assets/roster/259.jpg" alt="XXD Panel 259 · 米黄纤维纸·重复找形线·私人摘抄本" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-259"><strong>259</strong> · 米黄纤维纸·重复找形线·私人摘抄本</a><br><sub>把照片主体画成一页不完美墨线的古典诗稿，像艺术家多年后凭记忆画下的一瞬。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-260"><img src="./assets/roster/260.jpg" alt="XXD Panel 260 · 细线配圆印·几何抽象重组·线香纸盒" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-260"><strong>260</strong> · 细线配圆印·几何抽象重组·线香纸盒</a><br><sub>把照片收成一张由几何符号组成的记忆地图，主体很小，四周大片留白。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-261"><img src="./assets/roster/261.jpg" alt="XXD Panel 261 · 半幅彩铅景·负空间构图·民宿留言簿" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-261"><strong>261</strong> · 半幅彩铅景·负空间构图·民宿留言簿</a><br><sub>不画那个地方，只画它留下的感觉：彩铅和蜡笔画出的一小段记忆。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-262"><img src="./assets/roster/262.jpg" alt="XXD Panel 262 · 齿孔单格照·胶片框景·试片室样片" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-262"><strong>262</strong> · 齿孔单格照·胶片框景·试片室样片</a><br><sub>把照片主体收成一帧低饱和的旧电影残影，安静地悬在大片留白里。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-263"><img src="./assets/roster/263.jpg" alt="XXD Panel 263 · 齿孔小票面·雕版刻线·纪念首日封" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-263"><strong>263</strong> · 齿孔小票面·雕版刻线·纪念首日封</a><br><sub>把照片主体收成一枚小小的纪念图章，像一件被收藏起来的文化纪念品。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-264"><img src="./assets/roster/264.jpg" alt="XXD Panel 264 · 斜扫蜡笔色·低完成度速写·私人涂鸦簿" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-264"><strong>264</strong> · 斜扫蜡笔色·低完成度速写·私人涂鸦簿</a><br><sub>把照片收成私人速写本里的一页天真线稿：画得不完整，但情绪很满。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-265"><img src="./assets/roster/265.jpg" alt="XXD Panel 265 · 细枝小花环·水彩手绘·花店封口贴" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-265"><strong>265</strong> · 细枝小花环·水彩手绘·花店封口贴</a><br><sub>把照片主体收成一枚花叶围合的小徽记，像一个被保存下来的私人印记。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-266"><img src="./assets/roster/266.jpg" alt="XXD Panel 266 · 斑驳素色剪影·符号化提炼·棉纸吊牌" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-266"><strong>266</strong> · 斑驳素色剪影·符号化提炼·棉纸吊牌</a><br><sub>把照片主体提炼成一枚小小的极简符号，像文化机构或品牌的标识。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-267"><img src="./assets/roster/267.jpg" alt="XXD Panel 267 · 毛边小布片·手工平针缝·面料样本卡" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-267"><strong>267</strong> · 毛边小布片·手工平针缝·面料样本卡</a><br><sub>把照片主体做成一枚小小的布艺徽章：牛仔布、缝线、拼接和毛边。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-268"><img src="./assets/roster/268.jpg" alt="XXD Panel 268 · 极小一枚图记·符号化提炼·收藏小标签" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-268"><strong>268</strong> · 极小一枚图记·符号化提炼·收藏小标签</a><br><sub>把照片主体收成一个极小、安静、像私人收藏标记的视觉符号。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-269"><img src="./assets/roster/269.jpg" alt="XXD Panel 269 · 虚线圆套器物·半调网点·实验记录单" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-269"><strong>269</strong> · 虚线圆套器物·半调网点·实验记录单</a><br><sub>把照片主体收成实验手册里的一个小型概念符号：墨线、网点和少量色块。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-270"><img src="./assets/roster/270.jpg" alt="XXD Panel 270 · 单色圆徽·木刻版画·金石印谱" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-270"><strong>270</strong> · 单色圆徽·木刻版画·金石印谱</a><br><sub>把照片主体收成一枚东方印章般的小图腾，小而庄重，四周大片留白。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-271"><img src="./assets/roster/271.jpg" alt="XXD Panel 271 · 漏白专色徽·丝网印刷·亚麻织标" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-271"><strong>271</strong> · 漏白专色徽·丝网印刷·亚麻织标</a><br><sub>把照片主体收成一枚民艺印刷感的私人徽记：一个轮廓、几块专色、纸上的油墨。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-272"><img src="./assets/roster/272.jpg" alt="XXD Panel 272 · 黑墨小角色·手绘简笔画·画师签绘" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-272"><strong>272</strong> · 黑墨小角色·手绘简笔画·画师签绘</a><br><sub>把照片主体收成一个有一点表情和脾气的黑白手绘小角色。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-273"><img src="./assets/roster/273.jpg" alt="XXD Panel 273 · 枝叶金圆框·新艺术线描·庄园纹章" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-273"><strong>273</strong> · 枝叶金圆框·新艺术线描·庄园纹章</a><br><sub>把照片主体收成一枚新艺术风格的细线纹章，只点一种颜色。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-274"><img src="./assets/roster/274.jpg" alt="XXD Panel 274 · 糖果彩粉线·黑底蜡笔勾勒·儿童刮画纸" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-274"><strong>274</strong> · 糖果彩粉线·黑底蜡笔勾勒·儿童刮画纸</a><br><sub>在黑色纸面上，用发光般的彩色蜡笔线条把照片主体画成一枚小标志。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-275"><img src="./assets/roster/275.jpg" alt="XXD Panel 275 · 不封边小景·干画笔平涂·咖啡豆纸袋" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-275"><strong>275</strong> · 不封边小景·干画笔平涂·咖啡豆纸袋</a><br><sub>把照片主体收成一枚圆润、略笨、像印在旧绘本里的手工小徽章。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-276"><img src="./assets/roster/276.jpg" alt="XXD Panel 276 · 铅灰辅助线·复合投影·档案测绘稿" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-276"><strong>276</strong> · 铅灰辅助线·复合投影·档案测绘稿</a><br><sub>把照片里的结构拆开，叠成一份极细线条的未完成空间研究。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-277"><img src="./assets/roster/277.jpg" alt="XXD Panel 277 · 浮空小色块·几何化概括·品牌商标稿" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-277"><strong>277</strong> · 浮空小色块·几何化概括·品牌商标稿</a><br><sub>把照片主体收成一个用几何剪影和扁平色块拼成的现代主义小符号。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-278"><img src="./assets/roster/278.jpg" alt="XXD Panel 278 · 限定色块面·丝网套印·伴手礼盒面" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-278"><strong>278</strong> · 限定色块面·丝网套印·伴手礼盒面</a><br><sub>把照片主体剪成一枚几何色块拼成、带丝网印刷感的剪纸小印章。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-279"><img src="./assets/roster/279.jpg" alt="XXD Panel 279 · 圆弧套着色块·几何解构·印刷打样单" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-279"><strong>279</strong> · 圆弧套着色块·几何解构·印刷打样单</a><br><sub>把照片主体压成一枚由几何模块、细线和小编号组成的后数字抽象标识。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-280"><img src="./assets/roster/280.jpg" alt="XXD Panel 280 · 小像素徽章·瑞士网格·测量记录单" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-280"><strong>280</strong> · 小像素徽章·瑞士网格·测量记录单</a><br><sub>把照片主体收成档案页上一枚低分辨率、只亮一点信号色的像素徽记。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-281"><img src="./assets/roster/281.jpg" alt="XXD Panel 281 · 扁平小物件·极简拟人化·纯棉文化衫" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-281"><strong>281</strong> · 扁平小物件·极简拟人化·纯棉文化衫</a><br><sub>把照片主体收成一个扁平、深色、面无表情却有一点生命感的小象形。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-282"><img src="./assets/roster/282.jpg" alt="XXD Panel 282 · 淡彩雾影·半透明叠层·显微载玻片" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-282"><strong>282</strong> · 淡彩雾影·半透明叠层·显微载玻片</a><br><sub>把照片主体柔化成一枚半透明叠层、乳白粉彩的抽象小标识。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-283"><img src="./assets/roster/283.jpg" alt="XXD Panel 283 · 宽边大圆环·有限色套印·航天臂章" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-283"><strong>283</strong> · 宽边大圆环·有限色套印·航天臂章</a><br><sub>把照片主体收成一枚像被太空时代某个机构正式发行过的徽章。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-284"><img src="./assets/roster/284.jpg" alt="XXD Panel 284 · 日月大圆章·半调网点印刷·科考站铁牌" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-284"><strong>284</strong> · 日月大圆章·半调网点印刷·科考站铁牌</a><br><sub>把照片主体放进几何框里，印成一枚冷暖对撞的微型纪念碑。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-285"><img src="./assets/roster/285.jpg" alt="XXD Panel 285 · 深蓝底圆框·硬边专色套印·探险队队徽" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-285"><strong>285</strong> · 深蓝底圆框·硬边专色套印·探险队队徽</a><br><sub>把照片主体印成一枚粗轮廓、带网点油墨的邮票式科学纪念章。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-286"><img src="./assets/roster/286.jpg" alt="XXD Panel 286 · 星月丝带环·孔版印刷·梦境神谕牌" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-286"><strong>286</strong> · 星月丝带环·孔版印刷·梦境神谕牌</a><br><sub>把照片里最值得留下的一个意象，收成一枚轻盈、略带奇异感的粉彩小图腾。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-287"><img src="./assets/roster/287.jpg" alt="XXD Panel 287 · 粗纸微缩小物·不透明水粉·手作吊牌" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-287"><strong>287</strong> · 粗纸微缩小物·不透明水粉·手作吊牌</a><br><sub>把照片主体收成大片空白纸上一个很小的、像被画出来的小生命。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-288"><img src="./assets/roster/288.jpg" alt="XXD Panel 288 · 星芒圆环·铜版画刻线·自然史图版" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-288"><strong>288</strong> · 星芒圆环·铜版画刻线·自然史图版</a><br><sub>把照片主体收成一枚像古代学者记录过的、细刻线画在羊皮纸色上的研究徽章。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-289"><img src="./assets/roster/289.jpg" alt="XXD Panel 289 · 民艺小图腾·干刷水粉·杂货小吊牌" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-289"><strong>289</strong> · 民艺小图腾·干刷水粉·杂货小吊牌</a><br><sub>把照片主体收成一枚放大了特征、像手工印出来的稚拙民艺小符号。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-290"><img src="./assets/roster/290.jpg" alt="XXD Panel 290 · 麻纸小物件·手工版画套印·杂货封口贴" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-290"><strong>290</strong> · 麻纸小物件·手工版画套印·杂货封口贴</a><br><sub>把照片主体收成旧绘本里一枚轮廓发抖、颜色褪旧的民间小符号。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-291"><img src="./assets/roster/291.jpg" alt="XXD Panel 291 · 毛边蜡笔画·粗纸干擦·儿童图画本" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-291"><strong>291</strong> · 毛边蜡笔画·粗纸干擦·儿童图画本</a><br><sub>把照片主体收成一个圆润、柔软、像童话角色标记的温柔小图腾。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-292"><img src="./assets/roster/292.jpg" alt="XXD Panel 292 · 悬空单件小物·蜡笔干擦·厚纸杯垫" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-292"><strong>292</strong> · 悬空单件小物·蜡笔干擦·厚纸杯垫</a><br><sub>把照片主体收成一个像凭记忆随手画下的情绪小图标，像私人手账里的标记。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-293"><img src="./assets/roster/293.jpg" alt="XXD Panel 293 · 圆滚日常物件·蜡笔干擦·搪瓷小托盘" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-293"><strong>293</strong> · 圆滚日常物件·蜡笔干擦·搪瓷小托盘</a><br><sub>把照片主体压成旧纸上一枚略笨、有一点小表情的诗意小章。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-294"><img src="./assets/roster/294.jpg" alt="XXD Panel 294 · 一小团黑线·粗笔反复描边·空白草稿纸" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-294"><strong>294</strong> · 一小团黑线·粗笔反复描边·空白草稿纸</a><br><sub>从照片里只留下一枚极小的黑白私人符号，空白占掉绝大部分画面。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-295"><img src="./assets/roster/295.jpg" alt="XXD Panel 295 · 圆钝小符号·干笔平涂·果酱瓶纸标" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-295"><strong>295</strong> · 圆钝小符号·干笔平涂·果酱瓶纸标</a><br><sub>把照片主体收成一个圆润、略失衡、暖而有点笨的私人小标志。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-296"><img src="./assets/roster/296.jpg" alt="XXD Panel 296 · 残缺炭墨痕·枯笔飞白·私章底稿" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-296"><strong>296</strong> · 残缺炭墨痕·枯笔飞白·私章底稿</a><br><sub>把照片主体收成一笔有速度和方向的炭笔或墨迹痕迹。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-297"><img src="./assets/roster/297.jpg" alt="XXD Panel 297 · 断线炭笔痕·格式塔闭合·器物随盒纸" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-297"><strong>297</strong> · 断线炭笔痕·格式塔闭合·器物随盒纸</a><br><sub>把照片主体收成一个轮廓断开、需要看的人自己补全的视觉暗号。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-298"><img src="./assets/roster/298.jpg" alt="XXD Panel 298 · 飞白黑炭痕·简笔符号提炼·画廊展品签" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-298"><strong>298</strong> · 飞白黑炭痕·简笔符号提炼·画廊展品签</a><br><sub>把照片主体收成一枚由炭笔、石墨和墨迹留下的半抽象小印记。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-299"><img src="./assets/roster/299.jpg" alt="XXD Panel 299 · 残边黑墨影·黑白二值化·旧复印件" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-299"><strong>299</strong> · 残边黑墨影·黑白二值化·旧复印件</a><br><sub>把照片主体收成一枚像被反复复印过、能认出却无法完全复原的黑白残档。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-300"><img src="./assets/roster/300.jpg" alt="XXD Panel 300 · 快散开的黑影·误差扩散抖动·旧档案卡" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-300"><strong>300</strong> · 快散开的黑影·误差扩散抖动·旧档案卡</a><br><sub>只用纯黑和纯白，把照片主体从空白里挖成一枚边缘衰减的小印章。</sub></td>
  </tr>
</table>

</details>

<details>
<summary><strong>301–350</strong></summary>

<table>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-301"><img src="./assets/roster/301.jpg" alt="XXD Panel 301 · 黑白碎点标·粗颗粒抖动·旧软盘标签" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-301"><strong>301</strong> · 黑白碎点标·粗颗粒抖动·旧软盘标签</a><br><sub>把照片里最强的识别点收成一枚像旧电脑里留下来的匿名黑白数字图腾。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-302"><img src="./assets/roster/302.jpg" alt="XXD Panel 302 · 蜡笔粗徽记·民艺符号化·杂货铺贴纸" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-302"><strong>302</strong> · 蜡笔粗徽记·民艺符号化·杂货铺贴纸</a><br><sub>保留原照片，把主体收成一枚温暖、有点幽默的新稚拙手工徽章。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-303"><img src="./assets/roster/303.jpg" alt="XXD Panel 303 · 平涂几何块·负形切割·品牌名片" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-303"><strong>303</strong> · 平涂几何块·负形切割·品牌名片</a><br><sub>保留原照片，把主体抽成一枚脱离原图也能成立的几何标志。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-304"><img src="./assets/roster/304.jpg" alt="XXD Panel 304 · 色块绕弧线·极简构成·艺术馆徽标" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-304"><strong>304</strong> · 色块绕弧线·极简构成·艺术馆徽标</a><br><sub>保留原照片，把主体的气质压成一枚有机与几何相互拉扯的抽象图腾。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-305"><img src="./assets/roster/305.jpg" alt="XXD Panel 305 · 白缝粗轮廓·丝网套印·棉麻小门帘" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-305"><strong>305</strong> · 白缝粗轮廓·丝网套印·棉麻小门帘</a><br><sub>保留原照片，把主体剪成一枚缩小后也认得出的剪纸丝网民艺符号。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-306"><img src="./assets/roster/306.jpg" alt="XXD Panel 306 · 白线彩块·丝网套印·工坊围裙" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-306"><strong>306</strong> · 白线彩块·丝网套印·工坊围裙</a><br><sub>保留原照片，在大片空白的纸面上只留下一个很小的民艺剪影。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-307"><img src="./assets/roster/307.jpg" alt="XXD Panel 307 · 彩块小印记·蜡笔干刷·器物养护卡" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-307"><strong>307</strong> · 彩块小印记·蜡笔干刷·器物养护卡</a><br><sub>保留原照片，把一个被记住的瞬间收成一个温暖的生活小符号。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-308"><img src="./assets/roster/308.jpg" alt="XXD Panel 308 · 稚拙色块画·丝网套印·民艺窗花" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-308"><strong>308</strong> · 稚拙色块画·丝网套印·民艺窗花</a><br><sub>保留原照片，把主体剪成一枚像从某个地方带回来的纸质文化徽章。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-309"><img src="./assets/roster/309.jpg" alt="XXD Panel 309 · 添一笔徽标·视觉双关·瓷碗底款" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-309"><strong>309</strong> · 添一笔徽标·视觉双关·瓷碗底款</a><br><sub>保留原照片，把主体收成一枚只动一处、第二眼才看出新意思的小徽章。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-310"><img src="./assets/roster/310.jpg" alt="XXD Panel 310 · 大圆块包小景·负空间构图·剧场海报" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-310"><strong>310</strong> · 大圆块包小景·负空间构图·剧场海报</a><br><sub>保留原照片，让一大块有机形体包着一个极小的亮色焦点，画出照片背后的情绪。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-311"><img src="./assets/roster/311.jpg" alt="XXD Panel 311 · 粗纹纤维纸·象形符号提炼·旅行标本签" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-311"><strong>311</strong> · 粗纹纤维纸·象形符号提炼·旅行标本签</a><br><sub>保留原照片，把主体收成像旧书或手工印章里的一个小象形图案。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-312"><img src="./assets/roster/312.jpg" alt="XXD Panel 312 · 粗颗粒色块·干蜡笔平涂·日记本插画" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-312"><strong>312</strong> · 粗颗粒色块·干蜡笔平涂·日记本插画</a><br><sub>保留原照片，把主体收成旧童书里漂着的一枚安静的记忆小章。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-313"><img src="./assets/roster/313.jpg" alt="XXD Panel 313 · 彩墨小图徽·稚拙手绘·旅行纸杯垫" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-313"><strong>313</strong> · 彩墨小图徽·稚拙手绘·旅行纸杯垫</a><br><sub>保留原照片，把主体收成像在手帐里反复画过的一枚私人符号。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-314"><img src="./assets/roster/314.jpg" alt="XXD Panel 314 · 毛边淡彩块·粉蜡笔平涂·手工皂包纸" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-314"><strong>314</strong> · 毛边淡彩块·粉蜡笔平涂·手工皂包纸</a><br><sub>保留原照片，把主体收成旧童书里留下来的一枚记忆小印。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-315"><img src="./assets/roster/315.jpg" alt="XXD Panel 315 · 露白粗色块·手工丝网印·原浆纸杯套" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-315"><strong>315</strong> · 露白粗色块·手工丝网印·原浆纸杯套</a><br><sub>保留原照片，把一个轮廓、姿态或局部收成剪纸丝网的民艺文化标识。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-316"><img src="./assets/roster/316.jpg" alt="XXD Panel 316 · 毛毡小立体·极简符号化·旅行冰箱贴" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-316"><strong>316</strong> · 毛毡小立体·极简符号化·旅行冰箱贴</a><br><sub>保留原照片，把主体收成一枚像毛毡或软陶手工捏出来的小收藏雕塑。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-317"><img src="./assets/roster/317.jpg" alt="XXD Panel 317 · 粗边小徽记·手工丝网印·木柄印章盒" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-317"><strong>317</strong> · 粗边小徽记·手工丝网印·木柄印章盒</a><br><sub>保留原照片，把主体收成一个圆润、略笨、像长期用过的民艺小图腾。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-318"><img src="./assets/roster/318.jpg" alt="XXD Panel 318 · 彩铅小风景·粗纸平涂·面包房纸袋" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-318"><strong>318</strong> · 彩铅小风景·粗纸平涂·面包房纸袋</a><br><sub>保留原照片，把一段生活的气质收成一个温暖的绘本风小标志。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-319"><img src="./assets/roster/319.jpg" alt="XXD Panel 319 · 单景配圆点·油画棒干擦·粗纸签文" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-319"><strong>319</strong> · 单景配圆点·油画棒干擦·粗纸签文</a><br><sub>保留原照片，在白纸上留下一个诗意的小符号，外加一点轻轻的第二层意思。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-320"><img src="./assets/roster/320.jpg" alt="XXD Panel 320 · 赭黄圆日景·纸本干刷·手工茶包袋" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-320"><strong>320</strong> · 赭黄圆日景·纸本干刷·手工茶包袋</a><br><sub>保留原照片，把主体收成一个剪影优先、轮廓可以断开的角色小标记。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-321"><img src="./assets/roster/321.jpg" alt="XXD Panel 321 · 星芒孤景·木刻版画·旧纸书签" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-321"><strong>321</strong> · 星芒孤景·木刻版画·旧纸书签</a><br><sub>保留原照片，把主体墨印成旧植物手册或民俗图鉴里的一枚小图。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-322"><img src="./assets/roster/322.jpg" alt="XXD Panel 322 · 彩块小风景·丝网印刷·行李箱贴标" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-322"><strong>322</strong> · 彩块小风景·丝网印刷·行李箱贴标</a><br><sub>保留原照片，把主体重组成一枚先好看、再认得出的中世纪现代几何符号。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-323"><img src="./assets/roster/323.jpg" alt="XXD Panel 323 · 粗纤维纸底·手绘单线勾勒·咖啡馆杯垫" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-323"><strong>323</strong> · 粗纤维纸底·手绘单线勾勒·咖啡馆杯垫</a><br><sub>保留原照片，把主体用一根白色单线画在有质感的底上，像一家小店的标识。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-324"><img src="./assets/roster/324.jpg" alt="XXD Panel 324 · 毛边小风物·粉蜡笔干擦·手工护身符" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-324"><strong>324</strong> · 毛边小风物·粉蜡笔干擦·手工护身符</a><br><sub>保留原照片，把一份很大的情绪收进一个像护符般的微小物件里。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-325"><img src="./assets/roster/325.jpg" alt="XXD Panel 325 · 粗纸暗色徽·丝网版画肌理·火柴盒贴画" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-325"><strong>325</strong> · 粗纸暗色徽·丝网版画肌理·火柴盒贴画</a><br><sub>保留原照片，把主体收成一枚有时间感的个人神话图腾。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-326"><img src="./assets/roster/326.jpg" alt="XXD Panel 326 · 飞白小图腾·干笔拓印·酒坛封纸" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-326"><strong>326</strong> · 飞白小图腾·干笔拓印·酒坛封纸</a><br><sub>保留原照片，把主体收成干刷和粉笔做成、悬在空白里的克制粗拙图腾。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-327"><img src="./assets/roster/327.jpg" alt="XXD Panel 327 · 干墨小剪影·孔版套印·旧借书卡" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-327"><strong>327</strong> · 干墨小剪影·孔版套印·旧借书卡</a><br><sub>保留原照片，把主体收成像从旧儿童刊物里裁下来的一枚小印刷记号。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-328"><img src="./assets/roster/328.jpg" alt="XXD Panel 328 · 粗字简画·专色丝网印刷·旅行贴纸" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-328"><strong>328</strong> · 粗字简画·专色丝网印刷·旅行贴纸</a><br><sub>保留原照片，把主体收成一枚像模切贴纸的复古小志徽章。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-329"><img src="./assets/roster/329.jpg" alt="XXD Panel 329 · 淡彩歪线小景·极简符号提炼·茶席怀纸" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-329"><strong>329</strong> · 淡彩歪线小景·极简符号提炼·茶席怀纸</a><br><sub>保留原照片，用一根轻轻摇晃的细线画出一个安静的余裕小图标。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-330"><img src="./assets/roster/330.jpg" alt="XXD Panel 330 · 纸心一撮风景·彩铅干擦·旧相片背面" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-330"><strong>330</strong> · 纸心一撮风景·彩铅干擦·旧相片背面</a><br><sub>保留原照片，在手帐角落留下一枚只属于某个人的私人小印记。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-331"><img src="./assets/roster/331.jpg" alt="XXD Panel 331 · 墨绿花枝框·手工套色印刷·巧克力包纸" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-331"><strong>331</strong> · 墨绿花枝框·手工套色印刷·巧克力包纸</a><br><sub>保留原照片，把它改写成一页边缘讲故事、中央安静留白的旧故事书。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-332"><img src="./assets/roster/332.jpg" alt="XXD Panel 332 · 星月小风景·手工套色版画·粗纸小书签" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-332"><strong>332</strong> · 星月小风景·手工套色版画·粗纸小书签</a><br><sub>把照片里的主体收成一枚像从老故事书里留下来的小小印记。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-333"><img src="./assets/roster/333.jpg" alt="XXD Panel 333 · 靛蓝金圆环·浅浮雕·天文星盘" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-333"><strong>333</strong> · 靛蓝金圆环·浅浮雕·天文星盘</a><br><sub>把照片主体收成一枚像失落文明留下的电路浮雕小印章。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-334"><img src="./assets/roster/334.jpg" alt="XXD Panel 334 · 星月绕圆框·复古丝网套印·占星牌背" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-334"><strong>334</strong> · 星月绕圆框·复古丝网套印·占星牌背</a><br><sub>把照片主体收成一张中心一枚符号、四周纹样环绕的神话藏书票。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-335"><img src="./assets/roster/335.jpg" alt="XXD Panel 335 · 斑驳专色块·丝网印刷·手作贴纸" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-335"><strong>335</strong> · 斑驳专色块·丝网印刷·手作贴纸</a><br><sub>把照片主体收成一枚缩到很小也认得出的地下文化街头徽章。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-336"><img src="./assets/roster/336.jpg" alt="XXD Panel 336 · 圆光墨剪影·中轴嵌套构图·蚀刻铜版画" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-336"><strong>336</strong> · 圆光墨剪影·中轴嵌套构图·蚀刻铜版画</a><br><sub>把照片收成中轴和层层框架里的一枚安静、神秘的形而上小印章。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-337"><img src="./assets/roster/337.jpg" alt="XXD Panel 337 · 脏灰黑剪影·低保真像素·旧网页快照" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-337"><strong>337</strong> · 脏灰黑剪影·低保真像素·旧网页快照</a><br><sub>把照片主体收成标本框里一块像从旧互联网挖出来的低保真像素残片。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-338"><img src="./assets/roster/338.jpg" alt="XXD Panel 338 · 黑块一点彩·低保真栅格·旧系统弹窗" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-338"><strong>338</strong> · 黑块一点彩·低保真栅格·旧系统弹窗</a><br><sub>把照片主体收成一枚强剪影、弱信息、只留一个异常点的栅格残徽。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-339"><img src="./assets/roster/339.jpg" alt="XXD Panel 339 · 黑底暗金圆盘·金属浅浮雕·神殿铭文碑" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-339"><strong>339</strong> · 黑底暗金圆盘·金属浅浮雕·神殿铭文碑</a><br><sub>把照片的气质收成一枚被时间磨损过的未来浅浮雕纪念章。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-340"><img src="./assets/roster/340.jpg" alt="XXD Panel 340 · 黑墨小徽记·极简负空间·棉纸小吊牌" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-340"><strong>340</strong> · 黑墨小徽记·极简负空间·棉纸小吊牌</a><br><sub>把照片收成一枚极小的黑白记号，周围几乎全是空白。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-341"><img src="./assets/roster/341.jpg" alt="XXD Panel 341 · 半幅实景照·视觉同构·涂鸦拍立得" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-341"><strong>341</strong> · 半幅实景照·视觉同构·涂鸦拍立得</a><br><sub>让照片里最聪明的一处契机越过中线，在纸面上继续发生。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-342"><img src="./assets/roster/342.jpg" alt="XXD Panel 342 · 花叶星形空洞·同模冲孔·打孔纸片盘" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-342"><strong>342</strong> · 花叶星形空洞·同模冲孔·打孔纸片盘</a><br><sub>用同一枚模具给照片打孔，再让取下的碎片在纯色留白里重新聚合。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-343"><img src="./assets/roster/343.jpg" alt="XXD Panel 343 · 淡彩像素岛·错位柔影·微缩展牌" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-343"><strong>343</strong> · 淡彩像素岛·错位柔影·微缩展牌</a><br><sub>把照片主体收成一块居中悬浮、右下带柔影的淡彩像素小画。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-344"><img src="./assets/roster/344.jpg" alt="XXD Panel 344 · 圆角方地台·等距俯视建模·盲盒小场景" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-344"><strong>344</strong> · 圆角方地台·等距俯视建模·盲盒小场景</a><br><sub>把照片主体连同脚下一小片地面，做成立在圆角地台上的微缩模型。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-345"><img src="./assets/roster/345.jpg" alt="XXD Panel 345 · 暗底单亮块·无描边平涂·丝绒陈列板" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-345"><strong>345</strong> · 暗底单亮块·无描边平涂·丝绒陈列板</a><br><sub>把照片主体和身边几样东西压成平涂剪影，叠成一簇立在深色底上。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-346"><img src="./assets/roster/346.jpg" alt="XXD Panel 346 · 细亮线特写·长虹玻璃折射·杂志封面" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-346"><strong>346</strong> · 细亮线特写·长虹玻璃折射·杂志封面</a><br><sub>把照片主体推成满版近景，像隔着细密竖棱玻璃拍下的杂志封面。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-347"><img src="./assets/roster/347.jpg" alt="XXD Panel 347 · 披斗篷小旅人·水彩平涂·剧团定妆照" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-347"><strong>347</strong> · 披斗篷小旅人·水彩平涂·剧团定妆照</a><br><sub>让照片主体正面站好、披上小戏服，变成绘本里准备远行的角色。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-348"><img src="./assets/roster/348.jpg" alt="XXD Panel 348 · 浅底深墨点·手工钢笔点描·物种名录" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-348"><strong>348</strong> · 浅底深墨点·手工钢笔点描·物种名录</a><br><sub>把照片主体请进老博物图鉴，用同一种墨一点一点点成标本插图。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-349"><img src="./assets/roster/349.jpg" alt="XXD Panel 349 · 碎边圆角块·水彩平涂·手绘小瓷砖" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-349"><strong>349</strong> · 碎边圆角块·水彩平涂·手绘小瓷砖</a><br><sub>把照片主体和脚下一小块地方拆成圆角方块，像小岛浮在白底中间。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-350"><img src="./assets/roster/350.jpg" alt="XXD Panel 350 · 彩虹软糖团·喷枪柔光·精灵出没图" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-350"><strong>350</strong> · 彩虹软糖团·喷枪柔光·精灵出没图</a><br><sub>把照片角落画成浅淡线稿，让主体变成一只发光的彩虹软胖精灵。</sub></td>
  </tr>
</table>

</details>

<details>
<summary><strong>351–400</strong></summary>

<table>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-351"><img src="./assets/roster/351.jpg" alt="XXD Panel 351 · 歪扭粗黑大字·稚拙简笔画·市集小横幅" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-351"><strong>351</strong> · 歪扭粗黑大字·稚拙简笔画·市集小横幅</a><br><sub>把照片的隐喻写成一行歪扭的马克笔大字，让主体变成小涂鸦闯进字里。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-352"><img src="./assets/roster/352.jpg" alt="XXD Panel 352 · 蓬松大云朵·软铅笔线描·书店书签" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-352"><strong>352</strong> · 蓬松大云朵·软铅笔线描·书店书签</a><br><sub>把照片主体和身边几样小东西画成大云下面一个安静的黑线小景。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-353"><img src="./assets/roster/353.jpg" alt="XXD Panel 353 · 墨底白光锥·木口版画·古天文星图" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-353"><strong>353</strong> · 墨底白光锥·木口版画·古天文星图</a><br><sub>把照片主体压成地上的刻线小剪影，头顶升起一束巨大的点描光锥。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-354"><img src="./assets/roster/354.jpg" alt="XXD Panel 354 · 粗黑地面线·平涂色块·早教布书" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-354"><strong>354</strong> · 粗黑地面线·平涂色块·早教布书</a><br><sub>把照片主体画成粗墨线圈住的圆胖简笔形，站在一条粗黑地面线上。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-355"><img src="./assets/roster/355.jpg" alt="XXD Panel 355 · 沙雪凹大字·低角度斜光·户外品牌看板" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-355"><strong>355</strong> · 沙雪凹大字·低角度斜光·户外品牌看板</a><br><sub>从正上方看下去，主体小得像一粒，短词压成横贯地面的凹槽大字。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-356"><img src="./assets/roster/356.jpg" alt="XXD Panel 356 · 山脊后的巨影·柔边平涂·独立动画剧照" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-356"><strong>356</strong> · 山脊后的巨影·柔边平涂·独立动画剧照</a><br><sub>把照片主体放大成地平线后探出的巨脸，前景只留几个米粒小人。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-357"><img src="./assets/roster/357.jpg" alt="XXD Panel 357 · 暗室亮方框·逆光轮廓光·深夜放映单" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-357"><strong>357</strong> · 暗室亮方框·逆光轮廓光·深夜放映单</a><br><sub>把照片主体缩得很小，低低地放在暗室里唯一一块冷光前面。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-358"><img src="./assets/roster/358.jpg" alt="XXD Panel 358 · 上暖下冷雾·柔焦虚化·天文观测单" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-358"><strong>358</strong> · 上暖下冷雾·柔焦虚化·天文观测单</a><br><sub>把照片主体收成一团由暖沉到冷的光雾，斜套一条极细白轨道。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-359"><img src="./assets/roster/359.jpg" alt="XXD Panel 359 · 淡彩大剪影·画中画构图·图画日记本" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-359"><strong>359</strong> · 淡彩大剪影·画中画构图·图画日记本</a><br><sub>把照片主体收进淡色蜡笔大剪影，里面画一个比例全乱的小世界。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-360"><img src="./assets/roster/360.jpg" alt="XXD Panel 360 · 拼色方房子·细线平涂·剖面娃娃屋" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-360"><strong>360</strong> · 拼色方房子·细线平涂·剖面娃娃屋</a><br><sub>把照片主体嵌进粉彩色面拼成的方楼，植物从墙里长出来。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-361"><img src="./assets/roster/361.jpg" alt="XXD Panel 361 · 黑底渐变横条·单色平涂·复古印花卫衣" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-361"><strong>361</strong> · 黑底渐变横条·单色平涂·复古印花卫衣</a><br><sub>把照片主体收成平涂小图标，立在从暖亮到冷深的一叠横色条上。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-362"><img src="./assets/roster/362.jpg" alt="XXD Panel 362 · 一角刻度盘·圆点点阵排版·手持监测仪" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-362"><strong>362</strong> · 一角刻度盘·圆点点阵排版·手持监测仪</a><br><sub>把照片里最能认出的主体收成灰色线描徽章，放在从下方一角斜斜升起的浅灰圆盘上。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-363"><img src="./assets/roster/363.jpg" alt="XXD Panel 363 · 硬边白纸片·黑色蜡笔线描·剧组勘景照" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-363"><strong>363</strong> · 硬边白纸片·黑色蜡笔线描·剧组勘景照</a><br><sub>照片里的空间留着，主体换成白纸剪片，用粗蜡笔线描出来。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-364"><img src="./assets/roster/364.jpg" alt="XXD Panel 364 · 竖贯暖光柱·半调圆点阵·学院展海报" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-364"><strong>364</strong> · 竖贯暖光柱·半调圆点阵·学院展海报</a><br><sub>把照片主体收成大小不一的圆点，用一道细荧光光柱钉在点阵上。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-365"><img src="./assets/roster/365.jpg" alt="XXD Panel 365 · 出头铅笔框·跨框箭头批注·编辑改稿纸" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-365"><strong>365</strong> · 出头铅笔框·跨框箭头批注·编辑改稿纸</a><br><sub>把照片裁成偏右竖框，用出头铅笔线、手写批注和环绕小字排成暖白诗页。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-366"><img src="./assets/roster/366.jpg" alt="XXD Panel 366 · 竖条纹大字·点彩积色·博物书封" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-366"><strong>366</strong> · 竖条纹大字·点彩积色·博物书封</a><br><sub>把照片主体化为竖向重复的冷色点彩大形，配暖色竖线、微小剪影与对称条纹大字。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-367"><img src="./assets/roster/367.jpg" alt="XXD Panel 367 · 彩线横贯方框·对角均衡排版·案头插屏" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-367"><strong>367</strong> · 彩线横贯方框·对角均衡排版·案头插屏</a><br><sub>把照片裁成冷调特写方框，抽出一笔细线穿框出血，配竖排标题和两行短诗。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-368"><img src="./assets/roster/368.jpg" alt="XXD Panel 368 · 黑底三角光·喷枪点染·影院灯箱" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-368"><strong>368</strong> · 黑底三角光·喷枪点染·影院灯箱</a><br><sub>把照片主体压成暗场底部的缩微剪影，用逐行加宽的同色文字排成一束锥形微光。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-369"><img src="./assets/roster/369.jpg" alt="XXD Panel 369 · 白边抠像·异质道具嫁接·恶搞贴纸" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-369"><strong>369</strong> · 白边抠像·异质道具嫁接·恶搞贴纸</a><br><sub>把照片主体抠出夸张动作、嫁接异质道具，用干擦偏移描边贴成浅底拼贴。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-370"><img src="./assets/roster/370.jpg" alt="XXD Panel 370 · 双色厚涂天际·色域绘画·油画颜料盒" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-370"><strong>370</strong> · 双色厚涂天际·色域绘画·油画颜料盒</a><br><sub>提炼照片主次两色与走势，用刮刀厚涂与梳状干擦画成羽化交界的上下两段色域。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-371"><img src="./assets/roster/371.jpg" alt="XXD Panel 371 · 实物上的小人·尺度错位·柜台小立牌" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-371"><strong>371</strong> · 实物上的小人·尺度错位·柜台小立牌</a><br><sub>把照片核心主体抠到洁净冷白底上，让指尖大的黑线小人在边缘攀爬照料。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-372"><img src="./assets/roster/372.jpg" alt="XXD Panel 372 · 起伏褐细线·干擦罩染·床头小夜灯" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-372"><strong>372</strong> · 起伏褐细线·干擦罩染·床头小夜灯</a><br><sub>用颤笔单线和暖调粉彩，把照片主体画成起伏地平线上的稚拙小形。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-373"><img src="./assets/roster/373.jpg" alt="XXD Panel 373 · 浓色底白剪影·无轮廓平涂·厨房隔热垫" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-373"><strong>373</strong> · 浓色底白剪影·无轮廓平涂·厨房隔热垫</a><br><sub>把照片里的典型物件拆成无描边反白剪影，错位散落在饱和单色色场上。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-374"><img src="./assets/roster/374.jpg" alt="XXD Panel 374 · 荧光星爆·摄影蒙太奇·快闪预告牌" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-374"><strong>374</strong> · 荧光星爆·摄影蒙太奇·快闪预告牌</a><br><sub>把照片主体抠出放大平贴在暖奶油底上，撞上锯齿星爆、渐小圆点与马克笔大字。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-375"><img src="./assets/roster/375.jpg" alt="XXD Panel 375 · 白边实拍块·马克笔批注·日常拆解图" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-375"><strong>375</strong> · 白边实拍块·马克笔批注·日常拆解图</a><br><sub>把主体连贴身场景剪成白边抖线贴纸，在暖白底上配马克笔标题和对称短标注。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-376"><img src="./assets/roster/376.jpg" alt="XXD Panel 376 · 彩字夹剪影·马蒂斯剪纸·波普小海报" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-376"><strong>376</strong> · 彩字夹剪影·马蒂斯剪纸·波普小海报</a><br><sub>把照片主体剪成高纯单色大形，穿过暖奶油底上跳动的红黄蓝绿手剪大字。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-377"><img src="./assets/roster/377.jpg" alt="XXD Panel 377 · 鲜亮横带小队·彩铅错位填色·儿童信纸" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-377"><strong>377</strong> · 鲜亮横带小队·彩铅错位填色·儿童信纸</a><br><sub>把照片里的主体、物件和场景画成一排稚拙小角色，从底边纯色色带露出上半截。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-378"><img src="./assets/roster/378.jpg" alt="XXD Panel 378 · 圆胖大彩字·单线白描·市集招牌" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-378"><strong>378</strong> · 圆胖大彩字·单线白描·市集招牌</a><br><sub>把照片里的动作写成圆胖专色口语大字，让颤动单线涂鸦在字间穿插成日常小剧场。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-379"><img src="./assets/roster/379.jpg" alt="XXD Panel 379 · 亮色干刷痕·线色分离·文化衫图案" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-379"><strong>379</strong> · 亮色干刷痕·线色分离·文化衫图案</a><br><sub>把照片主体提炼成等粗黑线，浮在干刷飞白的亮色块上，配手写短标题和两行小对白。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-380"><img src="./assets/roster/380.jpg" alt="XXD Panel 380 · 粉彩横条块·破框构图·随手便利贴" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-380"><strong>380</strong> · 粉彩横条块·破框构图·随手便利贴</a><br><sub>把照片主体和一件小物画成出框蜡笔涂鸦，落在一块淡彩细横条纹底板上。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-381"><img src="./assets/roster/381.jpg" alt="XXD Panel 381 · 出头田字格·等粗黑单线·报纸漫画栏" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-381"><strong>381</strong> · 出头田字格·等粗黑单线·报纸漫画栏</a><br><sub>上方保留照片，下方用手抖黑线把日常编成四格漫画。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-382"><img src="./assets/roster/382.jpg" alt="XXD Panel 382 · 黑白三格框·密排排线·牛奶盒侧面" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-382"><strong>382</strong> · 黑白三格框·密排排线·牛奶盒侧面</a><br><sub>保留照片上半部，把主体和动作画成三格冷幽默分镜。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-383"><img src="./assets/roster/383.jpg" alt="XXD Panel 383 · 横排接力小队·钢笔线描·衣服洗水标" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-383"><strong>383</strong> · 横排接力小队·钢笔线描·衣服洗水标</a><br><sub>把照片主体和动作画成一串黑白线描角色，接力演出一出小戏。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-384"><img src="./assets/roster/384.jpg" alt="XXD Panel 384 · 横条开缝·正负形反转·房门勿扰牌" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-384"><strong>384</strong> · 横条开缝·正负形反转·房门勿扰牌</a><br><sub>上半保留照片，下半用单色横条和楔形开口露出主体一角。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-385"><img src="./assets/roster/385.jpg" alt="XXD Panel 385 · 排队小笑脸·圆头马克笔线·滚轮印章画" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-385"><strong>385</strong> · 排队小笑脸·圆头马克笔线·滚轮印章画</a><br><sub>把照片里的主体画成沿起伏地平线对话的简笔符号。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-386"><img src="./assets/roster/386.jpg" alt="XXD Panel 386 · 九宫格黑剪影·正负形反转·角色表情表" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-386"><strong>386</strong> · 九宫格黑剪影·正负形反转·角色表情表</a><br><sub>把照片主体化作黑白反白角色，在九格里做细微变奏。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-387"><img src="./assets/roster/387.jpg" alt="XXD Panel 387 · 顶气泡小队·毛笔干擦单线·绘本展招贴" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-387"><strong>387</strong> · 顶气泡小队·毛笔干擦单线·绘本展招贴</a><br><sub>照片主体变成横向行进的小角色，落在留白充足的绘本展签画面里。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-388"><img src="./assets/roster/388.jpg" alt="XXD Panel 388 · 深棕花边框·正负形镂空·帆布袋印花" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-388"><strong>388</strong> · 深棕花边框·正负形镂空·帆布袋印花</a><br><sub>把照片里的空间和主体收成一枚温厚的民艺徽记。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-389"><img src="./assets/roster/389.jpg" alt="XXD Panel 389 · 粗线出头框·单线涂鸦·心声留言板" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-389"><strong>389</strong> · 粗线出头框·单线涂鸦·心声留言板</a><br><sub>把照片里的具体动作变成大字心声、小人和一句拆台回话。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-390"><img src="./assets/roster/390.jpg" alt="XXD Panel 390 · 举牌嫌弃涂鸦·错位浅色平涂·帆布袋" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-390"><strong>390</strong> · 举牌嫌弃涂鸦·错位浅色平涂·帆布袋</a><br><sub>上半保留照片，下半把主体和一件物品画成嫌弃涂鸦。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-391"><img src="./assets/roster/391.jpg" alt="XXD Panel 391 · 一列纯色图标·正负形留白·规范手册" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-391"><strong>391</strong> · 一列纯色图标·正负形留白·规范手册</a><br><sub>把照片主体化成三种画法并列的单色图标组。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-392"><img src="./assets/roster/392.jpg" alt="XXD Panel 392 · 银灰宽胶带·错视画拼贴·白墙小装置" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-392"><strong>392</strong> · 银灰宽胶带·错视画拼贴·白墙小装置</a><br><sub>把照片主体抠成小簇，用斜贴银灰胶带钉在冷白墙面上。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-393"><img src="./assets/roster/393.jpg" alt="XXD Panel 393 · 巨型灰数字·景深分层·手机锁屏" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-393"><strong>393</strong> · 巨型灰数字·景深分层·手机锁屏</a><br><sub>把照片主体横向铺开，让它压住白底上的巨型浅色时间数字。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-394"><img src="./assets/roster/394.jpg" alt="XXD Panel 394 · 眯眼粉腮脸·干擦短排线·午睡眼罩" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-394"><strong>394</strong> · 眯眼粉腮脸·干擦短排线·午睡眼罩</a><br><sub>把照片主体画成松弛斜躺的小像，配上贴着轮廓的心声。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-395"><img src="./assets/roster/395.jpg" alt="XXD Panel 395 · 三连大头·粗马克笔干擦·涂鸦纸胶带" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-395"><strong>395</strong> · 三连大头·粗马克笔干擦·涂鸦纸胶带</a><br><sub>把照片主体画成黑白粗笔丧萌小人，沿中轴叠成三连。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-396"><img src="./assets/roster/396.jpg" alt="XXD Panel 396 · 淡粉腮红小画·乱线排涂·儿童贴纸书" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-396"><strong>396</strong> · 淡粉腮红小画·乱线排涂·儿童贴纸书</a><br><sub>上半保留照片，下半把主体画成稚拙的彩笔手账插画。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-397"><img src="./assets/roster/397.jpg" alt="XXD Panel 397 · 发光白剪影·过曝抹除·电影大堂照" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-397"><strong>397</strong> · 发光白剪影·过曝抹除·电影大堂照</a><br><sub>把照片化作冷灰电影剧照，让一位主体褪成发光的白色空影。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-398"><img src="./assets/roster/398.jpg" alt="XXD Panel 398 · 橙红大标题·线稿错位叠压·漫画便利贴" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-398"><strong>398</strong> · 橙红大标题·线稿错位叠压·漫画便利贴</a><br><sub>照片留在上方，下方用蜡笔把主体画成一幕松弛小剧场。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-399"><img src="./assets/roster/399.jpg" alt="XXD Panel 399 · 抖动黑轮廓·彩铅排线·旅行写生稿" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-399"><strong>399</strong> · 抖动黑轮廓·彩铅排线·旅行写生稿</a><br><sub>上半保留照片，下半用颤动墨线和一色点彩重画成绘本插画。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-400"><img src="./assets/roster/400.jpg" alt="XXD Panel 400 · 左栏单色巨字·瑞士网格·美术馆展签" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-400"><strong>400</strong> · 左栏单色巨字·瑞士网格·美术馆展签</a><br><sub>把照片主体收成单色剪影，排进竖向巨字与细线网格。</sub></td>
  </tr>
</table>

</details>

<details>
<summary><strong>401–450</strong></summary>

<table>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-401"><img src="./assets/roster/401.jpg" alt="XXD Panel 401 · 通栏粗体字·一点透视·观光招贴" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-401"><strong>401</strong> · 通栏粗体字·一点透视·观光招贴</a><br><sub>把照片场景收成单色线描旅行海报，配上站牌式通栏标题。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-402"><img src="./assets/roster/402.jpg" alt="XXD Panel 402 · 纯黑等高线·反白点描·野外地形图" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-402"><strong>402</strong> · 纯黑等高线·反白点描·野外地形图</a><br><sub>把照片主体绘成黑底白色点线构成的测绘图版。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-403"><img src="./assets/roster/403.jpg" alt="XXD Panel 403 · 炭黑粗厂名·限色平涂·老厂点心盒" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-403"><strong>403</strong> · 炭黑粗厂名·限色平涂·老厂点心盒</a><br><sub>把照片主体画成局部出框的平涂大形，配上中轴对称的复古厂牌题签。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-404"><img src="./assets/roster/404.jpg" alt="XXD Panel 404 · 歪斜反白大字·硬边平涂·街头价签" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-404"><strong>404</strong> · 歪斜反白大字·硬边平涂·街头价签</a><br><sub>把照片核心物件化作几何大形，用撞色斜叠字块沿外轮廓拼出轻快波普画面。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-405"><img src="./assets/roster/405.jpg" alt="XXD Panel 405 · 鲜亮切角大块·线面错位·潮牌购物袋" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-405"><strong>405</strong> · 鲜亮切角大块·线面错位·潮牌购物袋</a><br><sub>把照片主体化作放大的切角原色几何色块，配干笔错位粗墨线与俏皮品牌排字。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-406"><img src="./assets/roster/406.jpg" alt="XXD Panel 406 · 满格零一字符·硬边平涂·针式打印纸" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-406"><strong>406</strong> · 满格零一字符·硬边平涂·针式打印纸</a><br><sub>把照片主体转成冷灰白底上由数码字符与鲜亮色格构成的像素波普画面。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-407"><img src="./assets/roster/407.jpg" alt="XXD Panel 407 · 亮色方格阵·纵向像素拉伸·拼豆底板" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-407"><strong>407</strong> · 亮色方格阵·纵向像素拉伸·拼豆底板</a><br><sub>照片上半幅保持真实，下半幅化成明亮方格像素场，配上黑色导视标签。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-408"><img src="./assets/roster/408.jpg" alt="XXD Panel 408 · 纯黑大剪影·一比特位图·软件包装盒" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-408"><strong>408</strong> · 纯黑大剪影·一比特位图·软件包装盒</a><br><sub>上半保留照片，下半把主体化作黑白位图剪影与放射碎片。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-409"><img src="./assets/roster/409.jpg" alt="XXD Panel 409 · 锯齿黑印章·马克笔平涂·游园门票" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-409"><strong>409</strong> · 锯齿黑印章·马克笔平涂·游园门票</a><br><sub>照片留在上半幅，下半幅把主体画成粗线暖色涂鸦。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-410"><img src="./assets/roster/410.jpg" alt="XXD Panel 410 · 并肩套壳玩偶·异质嫁接·扭蛋说明纸" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-410"><strong>410</strong> · 并肩套壳玩偶·异质嫁接·扭蛋说明纸</a><br><sub>把照片里的主体和物件变成露出憨脸的角色，并肩列队。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-411"><img src="./assets/roster/411.jpg" alt="XXD Panel 411 · 粗黑手写大字·套色错位·摸鱼便利贴" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-411"><strong>411</strong> · 粗黑手写大字·套色错位·摸鱼便利贴</a><br><sub>把照片里的主体画成松弛的马克笔涂鸦，再配一句自嘲心声。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-412"><img src="./assets/roster/412.jpg" alt="XXD Panel 412 · 引线小标签·等粗单线描·展馆导览牌" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-412"><strong>412</strong> · 引线小标签·等粗单线描·展馆导览牌</a><br><sub>把照片主体化为圆润的黑线插画，配上醒目的标题与导览标签。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-413"><img src="./assets/roster/413.jpg" alt="XXD Panel 413 · 圆脸小萌物·硬边平涂·性格测试卡" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-413"><strong>413</strong> · 圆脸小萌物·硬边平涂·性格测试卡</a><br><sub>把照片主体和动作画成憨萌的类型卡角色。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-414"><img src="./assets/roster/414.jpg" alt="XXD Panel 414 · 粗黑线方框·马克笔线描·看图写话本" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-414"><strong>414</strong> · 粗黑线方框·马克笔线描·看图写话本</a><br><sub>照片留在上方，下方把主体和动作画成黑白绘图日记。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-415"><img src="./assets/roster/415.jpg" alt="XXD Panel 415 · 粉彩斜切窄条·分镜蒙太奇·车厢小吊旗" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-415"><strong>415</strong> · 粉彩斜切窄条·分镜蒙太奇·车厢小吊旗</a><br><sub>上半保留照片，下半把主体画成三段错位的斜切条带插画。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-416"><img src="./assets/roster/416.jpg" alt="XXD Panel 416 · 冷暖双格框·赛璐璐平涂·漫画小读本" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-416"><strong>416</strong> · 冷暖双格框·赛璐璐平涂·漫画小读本</a><br><sub>把照片主体画成前后反转的暖色图解漫画。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-417"><img src="./assets/roster/417.jpg" alt="XXD Panel 417 · 一剖一整实物·表层削刻·生活馆陈列照" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-417"><strong>417</strong> · 一剖一整实物·表层削刻·生活馆陈列照</a><br><sub>把照片主体转成一剖一整的成对实物静物。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-418"><img src="./assets/roster/418.jpg" alt="XXD Panel 418 · 淡彩几何纹·无墨压凹·石膏饰面板" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-418"><strong>418</strong> · 淡彩几何纹·无墨压凹·石膏饰面板</a><br><sub>把照片主体化作近白底上的单色凹刻几何符号。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-419"><img src="./assets/roster/419.jpg" alt="XXD Panel 419 · 瘦高巨字·文字蒙版嵌图·候车亭广告" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-419"><strong>419</strong> · 瘦高巨字·文字蒙版嵌图·候车亭广告</a><br><sub>把照片远景嵌进巨型窄字，让主体越过字形成为旅行编辑海报。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-420"><img src="./assets/roster/420.jpg" alt="XXD Panel 420 · 粉彩巨白字·双色调映射·赛事票根" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-420"><strong>420</strong> · 粉彩巨白字·双色调映射·赛事票根</a><br><sub>照片主体融入粉彩双色场域，巨字与花体弧线围绕成赛事票根海报。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-421"><img src="./assets/roster/421.jpg" alt="XXD Panel 421 · 盘旋薄彩带·亚克力透叠·香氛陈列卡" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-421"><strong>421</strong> · 盘旋薄彩带·亚克力透叠·香氛陈列卡</a><br><sub>把照片主体化作沿中轴盘旋的透光薄带装置。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-422"><img src="./assets/roster/422.jpg" alt="XXD Panel 422 · 圆脸小物件·毛边墨线手绘·模切贴纸" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-422"><strong>422</strong> · 圆脸小物件·毛边墨线手绘·模切贴纸</a><br><sub>把照片里的物件和人物画成围绕白色块面的憨萌漫画群像。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-423"><img src="./assets/roster/423.jpg" alt="XXD Panel 423 · 实拍绕黑线·摄影蒙太奇·小店橱窗贴" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-423"><strong>423</strong> · 实拍绕黑线·摄影蒙太奇·小店橱窗贴</a><br><sub>上半保留照片，下半把主体裁切、圆形与单线涂鸦编成生活海报。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-424"><img src="./assets/roster/424.jpg" alt="XXD Panel 424 · 电脑小窗口·喷枪柔雾·电子行程单" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-424"><strong>424</strong> · 电脑小窗口·喷枪柔雾·电子行程单</a><br><sub>照片主体浮在单色柔雾方窗中，轨道线与像素方格点出轻盈节奏。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-425"><img src="./assets/roster/425.jpg" alt="XXD Panel 425 · 淡彩撕边色块·半透明罩染·花草纸灯罩" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-425"><strong>425</strong> · 淡彩撕边色块·半透明罩染·花草纸灯罩</a><br><sub>把照片的纹理拓成斜向色块，让微缩点景落在暖白纸面上。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-426"><img src="./assets/roster/426.jpg" alt="XXD Panel 426 · 单块出界色·蜡笔干擦·饼干铁盒盖" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-426"><strong>426</strong> · 单块出界色·蜡笔干擦·饼干铁盒盖</a><br><sub>保留上方照片，把主体画成暖白纸上的单线蜡笔图，并点染一处亮色。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-427"><img src="./assets/roster/427.jpg" alt="XXD Panel 427 · 深底粉彩竖字·摄影蒙太奇·特展条屏" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-427"><strong>427</strong> · 深底粉彩竖字·摄影蒙太奇·特展条屏</a><br><sub>把主体表面的微距铺成底图，再将完整主体置于中央。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-428"><img src="./assets/roster/428.jpg" alt="XXD Panel 428 · 横纹方章·冷暖双色分工·车站集章册" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-428"><strong>428</strong> · 横纹方章·冷暖双色分工·车站集章册</a><br><sub>把照片主体收成暖灰底上的双色方印，冷色管字与线，暖色管主体。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-429"><img src="./assets/roster/429.jpg" alt="XXD Panel 429 · 黑底白齿边·黑白木刻版画·影院存根" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-429"><strong>429</strong> · 黑底白齿边·黑白木刻版画·影院存根</a><br><sub>把照片主体刻成黑白木刻，印上齿孔白票，反白浮在纯黑底上。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-430"><img src="./assets/roster/430.jpg" alt="XXD Panel 430 · 浓墨大剪影·反白勾线·民俗黄历页" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-430"><strong>430</strong> · 浓墨大剪影·反白勾线·民俗黄历页</a><br><sub>上半留着原照片，下半把主体收成黄历格里的实心墨剪影。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-431"><img src="./assets/roster/431.jpg" alt="XXD Panel 431 · 鲜亮圆角卡·错位硬投影·出厂合格证" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-431"><strong>431</strong> · 鲜亮圆角卡·错位硬投影·出厂合格证</a><br><sub>把照片主体收成双色平涂大形，浮在鲜亮色底的白卡片上。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-432"><img src="./assets/roster/432.jpg" alt="XXD Panel 432 · 彩色点阵字·光泽黏土渲染·游戏开机屏" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-432"><strong>432</strong> · 彩色点阵字·光泽黏土渲染·游戏开机屏</a><br><sub>把照片主体收成光泽黏土符号，用点阵挤出大字和斜向字带围住。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-433"><img src="./assets/roster/433.jpg" alt="XXD Panel 433 · 斑驳圆角框·双色套印·景区纪念章" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-433"><strong>433</strong> · 斑驳圆角框·双色套印·景区纪念章</a><br><sub>把照片主体收成方章里的几何徽记，一色粗线压在另一色点描上。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-434"><img src="./assets/roster/434.jpg" alt="XXD Panel 434 · 锯齿小方框·湿画法淡彩·旅行集邮贴" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-434"><strong>434</strong> · 锯齿小方框·湿画法淡彩·旅行集邮贴</a><br><sub>把照片里的场景收成淡彩齿孔邮票，票边写上月份邮戳和短注。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-435"><img src="./assets/roster/435.jpg" alt="XXD Panel 435 · 单色剪影·瑞士网格分栏·商品规格单" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-435"><strong>435</strong> · 单色剪影·瑞士网格分栏·商品规格单</a><br><sub>上半留照片，下半收成同色浅底上的实心剪影和规格小字。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-436"><img src="./assets/roster/436.jpg" alt="XXD Panel 436 · 粉彩胶囊带·等粗黑描边·文具贴纸包" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-436"><strong>436</strong> · 粉彩胶囊带·等粗黑描边·文具贴纸包</a><br><sub>上半保留照片，下半把物件收成冷白方格上的色带贴纸。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-437"><img src="./assets/roster/437.jpg" alt="XXD Panel 437 · 三行波浪字·等粗单线白描·手绘表情包" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-437"><strong>437</strong> · 三行波浪字·等粗单线白描·手绘表情包</a><br><sub>上半保留照片，下半收成纯白底上隔开的空心单线简笔，上方叠写心声。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-438"><img src="./assets/roster/438.jpg" alt="XXD Panel 438 · 电光蓝涂鸦·等粗圆头线·掌机对话窗" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-438"><strong>438</strong> · 电光蓝涂鸦·等粗圆头线·掌机对话窗</a><br><sub>把照片的主体和一件伴随物收成电光群青的空心简笔，底下配一句小游戏对白。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-439"><img src="./assets/roster/439.jpg" alt="XXD Panel 439 · 波浪线对白·等粗单线勾勒·书脚小漫画" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-439"><strong>439</strong> · 波浪线对白·等粗单线勾勒·书脚小漫画</a><br><sub>把照片里的人和物收成会说话的简笔，沿波浪地平线一问一答。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-440"><img src="./assets/roster/440.jpg" alt="XXD Panel 440 · 淡彩多边形·彩铅干擦·胶带分装板" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-440"><strong>440</strong> · 淡彩多边形·彩铅干擦·胶带分装板</a><br><sub>把照片里的物件、动作和场景收成白底上一小簇稚拙贴纸。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-441"><img src="./assets/roster/441.jpg" alt="XXD Panel 441 · 扒边小圆脸·亮色带横切·软糖包装袋" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-441"><strong>441</strong> · 扒边小圆脸·亮色带横切·软糖包装袋</a><br><sub>把照片的主体和一件物件收成圆钝点眼角色，只让上半身探出底部色带。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-442"><img src="./assets/roster/442.jpg" alt="XXD Panel 442 · 黑白同心环·黏土渲染·当代雕塑展台" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-442"><strong>442</strong> · 黑白同心环·黏土渲染·当代雕塑展台</a><br><sub>把照片主体缩成哑光单色小像，立在浅暖灰上的黑白同心环中央。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-443"><img src="./assets/roster/443.jpg" alt="XXD Panel 443 · 纯色大圆盘·摄影蒙太奇·工程测绘图" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-443"><strong>443</strong> · 纯色大圆盘·摄影蒙太奇·工程测绘图</a><br><sub>把照片主体剪成单色高反差剪影，斜叠在暖白底的硬边圆盘上。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-444"><img src="./assets/roster/444.jpg" alt="XXD Panel 444 · 黑底白星环·拱形窗蒙版·单曲黑胶袋" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-444"><strong>444</strong> · 黑底白星环·拱形窗蒙版·单曲黑胶袋</a><br><sub>把照片里最有情绪的一角裁进近黑拱窗，细白轨道斜穿而过。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-445"><img src="./assets/roster/445.jpg" alt="XXD Panel 445 · 大号红数字·单色线描·手撕老日历" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-445"><strong>445</strong> · 大号红数字·单色线描·手撕老日历</a><br><sub>上半保留照片，下半画成洁白底上的朱红手撕日历，左侧压着巨大数字。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-446"><img src="./assets/roster/446.jpg" alt="XXD Panel 446 · 方框特写·单色矢量线描·物件清单" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-446"><strong>446</strong> · 方框特写·单色矢量线描·物件清单</a><br><sub>把照片里的物件收进同样大的单色线描方框，旁边竖着工牌小字。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-447"><img src="./assets/roster/447.jpg" alt="XXD Panel 447 · 奶油白圈字·破框叠压·独立乐队卡带" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-447"><strong>447</strong> · 奶油白圈字·破框叠压·独立乐队卡带</a><br><sub>把照片收成居中的黑白小相片，奶油白圈字横贯并破出相框。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-448"><img src="./assets/roster/448.jpg" alt="XXD Panel 448 · 粉彩九宫格·尺度错位特写·邮票小全张" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-448"><strong>448</strong> · 粉彩九宫格·尺度错位特写·邮票小全张</a><br><sub>把照片拆成暖白底上交错的双色小格，上下各写半句随笔。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-449"><img src="./assets/roster/449.jpg" alt="XXD Panel 449 · 空心黑线形·瑞士网格法·藏品编目表" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-449"><strong>449</strong> · 空心黑线形·瑞士网格法·藏品编目表</a><br><sub>把照片主体收成发颤的空心黑线，下面用档案短词和序号托住。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-450"><img src="./assets/roster/450.jpg" alt="XXD Panel 450 · 荧光色抠像·点阵等宽字·站台信息屏" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-450"><strong>450</strong> · 荧光色抠像·点阵等宽字·站台信息屏</a><br><sub>把照片主体抠成单一荧光暖色，穿进冷灰底上的黑色点阵字。</sub></td>
  </tr>
</table>

</details>

<details>
<summary><strong>451–500</strong></summary>

<table>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-451"><img src="./assets/roster/451.jpg" alt="XXD Panel 451 · 左侧纯色带·等轴测线稿·设备参数表" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-451"><strong>451</strong> · 左侧纯色带·等轴测线稿·设备参数表</a><br><sub>把照片主体收成单色等轴测线稿，左缘一条色带，旁边配上规格表。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-452"><img src="./assets/roster/452.jpg" alt="XXD Panel 452 · 彩条三联牌·正负反相·旧商品侧标" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-452"><strong>452</strong> · 彩条三联牌·正负反相·旧商品侧标</a><br><sub>把照片收成暖白底上的斜轴测条纹图标，中间一件正负反相。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-453"><img src="./assets/roster/453.jpg" alt="XXD Panel 453 · 单色六格带·像素化降解·镜头校准板" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-453"><strong>453</strong> · 单色六格带·像素化降解·镜头校准板</a><br><sub>把照片主体收成专色横带里的反白剪影，再逐格碎成几何色块。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-454"><img src="./assets/roster/454.jpg" alt="XXD Panel 454 · 斜向虚点·单色象形图解·机舱安全卡" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-454"><strong>454</strong> · 斜向虚点·单色象形图解·机舱安全卡</a><br><sub>把照片里的主体、动作和物件收成单色象形，沿虚点折线串成路线。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-455"><img src="./assets/roster/455.jpg" alt="XXD Panel 455 · 蓝线棋盘格·有序抖动混色·桌面小图标" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-455"><strong>455</strong> · 蓝线棋盘格·有序抖动混色·桌面小图标</a><br><sub>把照片主体收成冷白屏上的早期电脑位图，棋盘格代替明暗，中轴压一块网格。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-456"><img src="./assets/roster/456.jpg" alt="XXD Panel 456 · 纯白大剪影·硬边平涂·文库本封皮" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-456"><strong>456</strong> · 纯白大剪影·硬边平涂·文库本封皮</a><br><sub>把主体压成纯白负形，用暖调几何色块配成期刊封面。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-457"><img src="./assets/roster/457.jpg" alt="XXD Panel 457 · 亮底白格架·等粗单线描·儿童识物卡" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-457"><strong>457</strong> · 亮底白格架·等粗单线描·儿童识物卡</a><br><sub>把主体和典型物件收成对称白形，在单色色场里切成格。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-458"><img src="./assets/roster/458.jpg" alt="XXD Panel 458 · 荧光双色块·平行斜排线·瑞士色票" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-458"><strong>458</strong> · 荧光双色块·平行斜排线·瑞士色票</a><br><sub>把照片主体收成直线、正圆和半圆弧，用荧光排线织成色面。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-459"><img src="./assets/roster/459.jpg" alt="XXD Panel 459 · 彩色几何长卷·硬边平涂·风琴折册" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-459"><strong>459</strong> · 彩色几何长卷·硬边平涂·风琴折册</a><br><sub>把照片的主体和空间收成暖米色底上的硬边色块横带。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-460"><img src="./assets/roster/460.jpg" alt="XXD Panel 460 · 粉彩大标题·等粗单线描边·景区导览图" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-460"><strong>460</strong> · 粉彩大标题·等粗单线描边·景区导览图</a><br><sub>上半留着照片，下半收成高调粉彩的单线平涂导览，谷形景物托住标题和一句对白。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-461"><img src="./assets/roster/461.jpg" alt="XXD Panel 461 · 错落小隔间·点描阴影·翻翻机关书" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-461"><strong>461</strong> · 错落小隔间·点描阴影·翻翻机关书</a><br><sub>上半留着照片，下半剖成错落隔间，小人日常托着店招题签。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-462"><img src="./assets/roster/462.jpg" alt="XXD Panel 462 · 彩线网格板·两点透视·钢构模型" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-462"><strong>462</strong> · 彩线网格板·两点透视·钢构模型</a><br><sub>把照片主体收成板片和细杆，用多色线网立在粗黑地平线上。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-463"><img src="./assets/roster/463.jpg" alt="XXD Panel 463 · 单色几何簇·图底反转·素白瓷板画" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-463"><strong>463</strong> · 单色几何簇·图底反转·素白瓷板画</a><br><sub>把照片主体收成暖灰底上的单色几何碎片，靠底色补全体积。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-464"><img src="./assets/roster/464.jpg" alt="XXD Panel 464 · 黑剪影细线网·点线面构成·电路示意图" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-464"><strong>464</strong> · 黑剪影细线网·点线面构成·电路示意图</a><br><sub>把照片主体收成浓黑剪影，旁边物件拆成细线节点网。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-465"><img src="./assets/roster/465.jpg" alt="XXD Panel 465 · 钴蓝单色簇·清线派线描·咖啡馆纸巾" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-465"><strong>465</strong> · 钴蓝单色簇·清线派线描·咖啡馆纸巾</a><br><sub>把照片收成平视的正立面小景，只用一种鲜亮钴蓝清线。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-466"><img src="./assets/roster/466.jpg" alt="XXD Panel 466 · 斜墙上的大字·等轴测投影·建筑剖面图" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-466"><strong>466</strong> · 斜墙上的大字·等轴测投影·建筑剖面图</a><br><sub>把照片剖开成暖灰底上的等轴测白描小间，斜立面贴一行题签。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-467"><img src="./assets/roster/467.jpg" alt="XXD Panel 467 · 宽扁粗大字·正立面图式·老铺商标贴" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-467"><strong>467</strong> · 宽扁粗大字·正立面图式·老铺商标贴</a><br><sub>把照片收成暖灰底上的单色正立面线描，标题字再印回物件上。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-468"><img src="./assets/roster/468.jpg" alt="XXD Panel 468 · 单色大圆盘·阴刻反白·野外观察手册" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-468"><strong>468</strong> · 单色大圆盘·阴刻反白·野外观察手册</a><br><sub>把照片的主体收成暖白底上的单色大形，用反白线和点阵刻出。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-469"><img src="./assets/roster/469.jpg" alt="XXD Panel 469 · 横排三段景·等粗线描·小店招牌" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-469"><strong>469</strong> · 横排三段景·等粗线描·小店招牌</a><br><sub>把照片收成同一地平线上的三段单色简笔，下面配一个粗圆字标。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-470"><img src="./assets/roster/470.jpg" alt="XXD Panel 470 · 朱红一小簇·断笔留口·米白马克杯" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-470"><strong>470</strong> · 朱红一小簇·断笔留口·米白马克杯</a><br><sub>上半留着照片，下半用朱红颤线在暖米底上画一小簇速写。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-471"><img src="./assets/roster/471.jpg" alt="XXD Panel 471 · 斜格浮台·等轴测投影·闯关攻略图" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-471"><strong>471</strong> · 斜格浮台·等轴测投影·闯关攻略图</a><br><sub>上半留着照片，下半拆成暖白底上的单色等轴错层浮台。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-472"><img src="./assets/roster/472.jpg" alt="XXD Panel 472 · 鲜色层叠景·等宽单线描·旅行帆布袋" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-472"><strong>472</strong> · 鲜色层叠景·等宽单线描·旅行帆布袋</a><br><sub>把照片收成冷白底上的单色等宽线描，叠成明快的城市全景。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-473"><img src="./assets/roster/473.jpg" alt="XXD Panel 473 · 彩扇菱格块·白缝镂空分隔·拼布被面" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-473"><strong>473</strong> · 彩扇菱格块·白缝镂空分隔·拼布被面</a><br><sub>把照片主体拆成白缝隔开的鲜亮几何纹样，在纯白底上紧邻嵌拼。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-474"><img src="./assets/roster/474.jpg" alt="XXD Panel 474 · 对称拱门格·硬边平涂·复古搪瓷牌" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-474"><strong>474</strong> · 对称拱门格·硬边平涂·复古搪瓷牌</a><br><sub>把照片主体和物件收进层叠矩形与拱形格室，用无轮廓鲜亮平涂拼成童趣复古插画。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-475"><img src="./assets/roster/475.jpg" alt="XXD Panel 475 · 一簇锐角色块·负空间显形·白漆书立" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-475"><strong>475</strong> · 一簇锐角色块·负空间显形·白漆书立</a><br><sub>把照片主体与光影收成暖白底上的单色阴影切面，受光面借留白显形。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-476"><img src="./assets/roster/476.jpg" alt="XXD Panel 476 · 拱形手写字·错位平涂·小圆镜背面" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-476"><strong>476</strong> · 拱形手写字·错位平涂·小圆镜背面</a><br><sub>把照片主体收成纯白底上的颤抖黑线简笔，用错位淡彩点亮，上方拱排手账短标题。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-477"><img src="./assets/roster/477.jpg" alt="XXD Panel 477 · 一串圆角框·无阴影平涂·打勾核对单" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-477"><strong>477</strong> · 一串圆角框·无阴影平涂·打勾核对单</a><br><sub>把照片拆成暖白底上的圆角几何分镜，用一根回环细线串起，底配勾选图注表。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-478"><img src="./assets/roster/478.jpg" alt="XXD Panel 478 · 星标细线框·硬边单色平涂·香薰蜡烛盒" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-478"><strong>478</strong> · 星标细线框·硬边单色平涂·香薰蜡烛盒</a><br><sub>把照片主体与动势收成单色扁笔主形，嵌进浅暖底上的细线框格徽章。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-479"><img src="./assets/roster/479.jpg" alt="XXD Panel 479 · 斜尺切色块·硬边平涂·科普挂图" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-479"><strong>479</strong> · 斜尺切色块·硬边平涂·科普挂图</a><br><sub>把照片主体收成暖白底上的鲜亮硬边色块，用标尺带、锚点框和角度弧切分标注。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-480"><img src="./assets/roster/480.jpg" alt="XXD Panel 480 · 斜切梯形块·无轮廓平涂·郊游明信片" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-480"><strong>480</strong> · 斜切梯形块·无轮廓平涂·郊游明信片</a><br><sub>把照片主体收成暖白底上无轮廓平涂的几何剪贴，配对角展签式书页排字。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-481"><img src="./assets/roster/481.jpg" alt="XXD Panel 481 · 折面彩块·无描边平涂·立体纸模" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-481"><strong>481</strong> · 折面彩块·无描边平涂·立体纸模</a><br><sub>把照片提炼成纯白底上的悬浮折面轴测切片，左上以主色细框配展签标题。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-482"><img src="./assets/roster/482.jpg" alt="XXD Panel 482 · 纯色底竖白条·正负形切分·地铁灯箱画" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-482"><strong>482</strong> · 纯色底竖白条·正负形切分·地铁灯箱画</a><br><sub>把照片主体收成饱和纯色场上的平涂几何剪影，切出浅亮负空间直抵深色底带。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-483"><img src="./assets/roster/483.jpg" alt="XXD Panel 483 · 纯黑几何块·负空间切缝·设计周胸牌" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-483"><strong>483</strong> · 纯黑几何块·负空间切缝·设计周胸牌</a><br><sub>把照片主体收成纯白底上的斜轴测黑块，以白缝切出立体并配单色点亮。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-484"><img src="./assets/roster/484.jpg" alt="XXD Panel 484 · 齐底鲜色块·包豪斯几何·美术馆展牌" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-484"><strong>484</strong> · 齐底鲜色块·包豪斯几何·美术馆展牌</a><br><sub>把照片主体和物件拆成纯白底上齐底嵌合的包豪斯几何块，相交处自动换色。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-485"><img src="./assets/roster/485.jpg" alt="XXD Panel 485 · 斜切亮色块·疏密点画渐隐·纪念邮折" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-485"><strong>485</strong> · 斜切亮色块·疏密点画渐隐·纪念邮折</a><br><sub>把照片主体画成极细透底墨线，落在斜切撞色双域与点彩渐隐里。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-486"><img src="./assets/roster/486.jpg" alt="XXD Panel 486 · 鲜亮折角块·错位平涂·风物图谱" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-486"><strong>486</strong> · 鲜亮折角块·错位平涂·风物图谱</a><br><sub>把照片主体画成纯白底粗黑简笔，衬以脱框折角亮色块、小符号与对角箭头。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-487"><img src="./assets/roster/487.jpg" alt="XXD Panel 487 · 彩圆叠波浪·硬边平涂·运动会秩序册" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-487"><strong>487</strong> · 彩圆叠波浪·硬边平涂·运动会秩序册</a><br><sub>把照片主体与节奏收成纯白底上的鲜亮叠圆波条，配异色圆点与顶端尖芒。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-488"><img src="./assets/roster/488.jpg" alt="XXD Panel 488 · 斜切单色块·木刻阴刻·版画展签" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-488"><strong>488</strong> · 斜切单色块·木刻阴刻·版画展签</a><br><sub>把照片收成暖白底上的微斜单色块，以阴刻反白和干擦刀痕刻出北欧民艺插画。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-489"><img src="./assets/roster/489.jpg" alt="XXD Panel 489 · 亮底白剪影·图底反转·展厅主题墙" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-489"><strong>489</strong> · 亮底白剪影·图底反转·展厅主题墙</a><br><sub>把照片主体收成鲜亮纯色底上的纯白大形与梯形基座，用极细单线错落分格。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-490"><img src="./assets/roster/490.jpg" alt="XXD Panel 490 · 鲜亮大底块·无轮廓平涂·游园入场券" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-490"><strong>490</strong> · 鲜亮大底块·无轮廓平涂·游园入场券</a><br><sub>把照片主体收成圆润平涂，从彩底上的浅色圆角票窗破框探出，连着撞色副券。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-491"><img src="./assets/roster/491.jpg" alt="XXD Panel 491 · 豆眼笑脸·油画棒平涂·童书贺卡" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-491"><strong>491</strong> · 豆眼笑脸·油画棒平涂·童书贺卡</a><br><sub>把照片主体和物件收成豆眼弧线的绒边油画棒大形，半掩在斜块后破框探出。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-492"><img src="./assets/roster/492.jpg" alt="XXD Panel 492 · 满铺亮底色·无轮廓平涂·北欧小抱枕" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-492"><strong>492</strong> · 满铺亮底色·无轮廓平涂·北欧小抱枕</a><br><sub>把照片主体和物件画成饱和纯底上的无轮廓平涂小簇，聚在同色椭圆底影上。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-493"><img src="./assets/roster/493.jpg" alt="XXD Panel 493 · 底边粉彩花·无轮廓平涂·儿童房墙画" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-493"><strong>493</strong> · 底边粉彩花·无轮廓平涂·儿童房墙画</a><br><sub>把照片里的景物变成暖奶油底上的柔雾粉彩，用巨幅物象环抱缩小的核心。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-494"><img src="./assets/roster/494.jpg" alt="XXD Panel 494 · 对称细弧线·光学失焦·相机取景框" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-494"><strong>494</strong> · 对称细弧线·光学失焦·相机取景框</a><br><sub>把照片主体化成柔雾粉彩底影，用浓墨细弧线和虚线排成瑞士档案图解。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-495"><img src="./assets/roster/495.jpg" alt="XXD Panel 495 · 亮色粗笔涂鸦·往复排线·活页本分隔片" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-495"><strong>495</strong> · 亮色粗笔涂鸦·往复排线·活页本分隔片</a><br><sub>把照片主体画成亮白底上的鲜亮单色马克笔涂鸦，排线透白，周围错落写着同笔心声。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-496"><img src="./assets/roster/496.jpg" alt="XXD Panel 496 · 细线绕黑框·无阴影平涂·专栏小插图" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-496"><strong>496</strong> · 细线绕黑框·无阴影平涂·专栏小插图</a><br><sub>把照片提炼成纯白底上的极简轮廓，用细黑框里破框打圈的鲜亮单线牵连小主体。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-497"><img src="./assets/roster/497.jpg" alt="XXD Panel 497 · 粉彩小画簇·断续墨线勾边·随笔小配图" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-497"><strong>497</strong> · 粉彩小画簇·断续墨线勾边·随笔小配图</a><br><sub>把照片主体和物件画成纯白底上的微颤墨线单彩简笔，配局部实黑与顶上一句心声。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-498"><img src="./assets/roster/498.jpg" alt="XXD Panel 498 · 粗黑线配亮色·无轮廓平涂·素白护照夹" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-498"><strong>498</strong> · 粗黑线配亮色·无轮廓平涂·素白护照夹</a><br><sub>把照片主体收成冷白底上的钝拙黑线简笔，一处焦点撤边跳出亮彩，下配两行展签图注。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-499"><img src="./assets/roster/499.jpg" alt="XXD Panel 499 · 鲜彩拆细格·无轮廓平涂·博物展签" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-499"><strong>499</strong> · 鲜彩拆细格·无轮廓平涂·博物展签</a><br><sub>把照片提炼成暖白底上的无轮廓平涂主图与白描线格，配偏右十字栏线排成日式图鉴。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-500"><img src="./assets/roster/500.jpg" alt="XXD Panel 500 · 没涂满的小画·断续炭笔线·杂货铺便签" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-500"><strong>500</strong> · 没涂满的小画·断续炭笔线·杂货铺便签</a><br><sub>把照片主体去背画成纯白底上的断续炭线干笔蜡彩，左旁斜排手账短标题。</sub></td>
  </tr>
</table>

</details>

<details>
<summary><strong>501–514</strong></summary>

<table>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-501"><img src="./assets/roster/501.jpg" alt="XXD Panel 501 · 黑块空心轮廓·粗蜡笔干擦·故事书尾花" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-501"><strong>501</strong> · 黑块空心轮廓·粗蜡笔干擦·故事书尾花</a><br><sub>把照片里的日常景物画成纯白底上的黑白蜡笔小簇，黑块与空心轮廓交替显形。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-502"><img src="./assets/roster/502.jpg" alt="XXD Panel 502 · 点阵纸手写字·微错位平涂·周末待办单" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-502"><strong>502</strong> · 点阵纸手写字·微错位平涂·周末待办单</a><br><sub>把照片主体和物件画在暖白微点阵底上，用钝笔抖线、微错位平涂与随手记做成手账。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-503"><img src="./assets/roster/503.jpg" alt="XXD Panel 503 · 彩弧与闪电·黑白粗网点·滑板底板画" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-503"><strong>503</strong> · 彩弧与闪电·黑白粗网点·滑板底板画</a><br><sub>把照片主体做成黑白粗点阵宽白边抠像，配单一亮色弧带、动势符号与展签排字。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-504"><img src="./assets/roster/504.jpg" alt="XXD Panel 504 · 鲜亮横排线·图底对置·记事小白板" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-504"><strong>504</strong> · 鲜亮横排线·图底对置·记事小白板</a><br><sub>把照片画成暖白底上的粗黑线与单色横排线马克笔插画，上方配一句手写随记。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-505"><img src="./assets/roster/505.jpg" alt="XXD Panel 505 · 阶梯细字框·等宽单线描·馆藏索引卡" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-505"><strong>505</strong> · 阶梯细字框·等宽单线描·馆藏索引卡</a><br><sub>把照片收成暖白底上的单色镂空等宽单线，上下配逐词套框的标题与展签。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-506"><img src="./assets/roster/506.jpg" alt="XXD Panel 506 · 竖排圆角条·斜向半调网点·相纸包装盒" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-506"><strong>506</strong> · 竖排圆角条·斜向半调网点·相纸包装盒</a><br><sub>把照片主体近景切进错落圆角竖条与圆窗，用单色粗点阵和展签小字印在暖白底上。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-507"><img src="./assets/roster/507.jpg" alt="XXD Panel 507 · 粗黑小涂鸦·彩笔干擦平涂·橡皮纸套" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-507"><strong>507</strong> · 粗黑小涂鸦·彩笔干擦平涂·橡皮纸套</a><br><sub>把照片主体画成暖白底粗黑单线简笔，仅用干擦平涂点亮焦点，上下各排一行手账短句。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-508"><img src="./assets/roster/508.jpg" alt="XXD Panel 508 · 满纸彩波点·负形镂空·土产盒封贴" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-508"><strong>508</strong> · 满纸彩波点·负形镂空·土产盒封贴</a><br><sub>把照片化成错排波点白底上的日式漏版平涂，波点从镂空处连续透出。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-509"><img src="./assets/roster/509.jpg" alt="XXD Panel 509 · 大号手写字·徒手单线白描·素纸茶单" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-509"><strong>509</strong> · 大号手写字·徒手单线白描·素纸茶单</a><br><sub>把照片主体收成浅暖素底上的极小颤线白描，用同一支颤笔写下疏朗标题和展签注释。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-510"><img src="./assets/roster/510.jpg" alt="XXD Panel 510 · 圆点框黑字·波普混媒拼贴·手账活页纸" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-510"><strong>510</strong> · 圆点框黑字·波普混媒拼贴·手账活页纸</a><br><sub>把照片主体抠成黑白点阵剪贴并嫁接手绘小物，撞进暖白底上的粉彩拼贴与手账大字。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-511"><img src="./assets/roster/511.jpg" alt="XXD Panel 511 · 鲜亮多边形·波普剪贴画·快闪纪念券" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-511"><strong>511</strong> · 鲜亮多边形·波普剪贴画·快闪纪念券</a><br><sub>把照片主体画成粗黑墨线简笔，垫在不规则平涂色片上聚成明快拼贴簇。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-512"><img src="./assets/roster/512.jpg" alt="XXD Panel 512 · 纯黑十字星芒·喷枪雾化·光学观测屏" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-512"><strong>512</strong> · 纯黑十字星芒·喷枪雾化·光学观测屏</a><br><sub>把照片主体化为纯黑底上的发光雾影剪影，用一道亮色锐角星芒纵刺定焦。</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-513"><img src="./assets/roster/513.jpg" alt="XXD Panel 513 · 双弧棋盘彩带·波普拼贴·潮玩挂卡" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-513"><strong>513</strong> · 双弧棋盘彩带·波普拼贴·潮玩挂卡</a><br><sub>把照片主体写实抠出叠在纯白底的双弧棋盘格前，穿插扁平涂鸦与街头贴签字。</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-514"><img src="./assets/roster/514.jpg" alt="XXD Panel 514 · 彩黑乱线团·宽笔干刷平涂·白墙挂画" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-514"><strong>514</strong> · 彩黑乱线团·宽笔干刷平涂·白墙挂画</a><br><sub>把照片焦点解构成彩黑乱线团，其余化作折角色带，中段留出素白空腔。</sub></td>
  </tr>
</table>

</details>

<!-- xxd-soldier-roster:end -->

## 常见问题

**要把全部风格都装上吗？** 不用。装你喜欢的几个就行。没装的风格它照样能介绍、能推荐，只是会标明「未安装」，装上之后才能出图。

**它怎么判断哪个风格适合？** 看照片里有什么（主体、场景、颜色、文字）和你说的用途与感觉，对照每个风格的说明来挑，并把理由告诉你。不会根据人的长相去猜国籍或喜好。

**会把几种风格混在一起吗？** 不会。每张图只交给一个风格，按那个风格自己的原始提示词画。

**和直接用某个风格有什么区别？** 已经知道要哪种，直接用那个编号的 Skill 最快。还没想好、想比较几种、或者要处理一整个文件夹时，用总目录。

**批量会不会串？** 不会。每张照片单独生成，不借用别的照片的颜色、文字或构图。整批只问一次设置。

**我的照片会发到哪里？** 只发给你自己的 Agent 所用的生图模型。Skill 不往别处上传，也不在输出里显示接口地址和密钥。

## 没有内置生图怎么配

需要一个支持 `gpt-image-2`（或兼容模型）的 OpenAI 兼容接口和它的 API Key。下面单独建一份配置，不影响你 Codex 本身的设置：

```bash
mkdir -p ~/.xxd-imagegen
cat > ~/.xxd-imagegen/config.toml <<'EOF'
model_provider = "image"

[model_providers.image]
base_url = "https://api.openai.com/v1"   # 或你的兼容接口
env_key = "XXD_IMAGE_API_KEY"
EOF

# 写进 ~/.zshrc 或 ~/.bashrc，让 Agent 也能读到
echo 'export XXD_IMAGEGEN_CODEX_DIR=~/.xxd-imagegen' >> ~/.zshrc
echo 'export XXD_IMAGE_API_KEY=你的密钥' >> ~/.zshrc
```

重开终端和 Agent 后，在本 Skill 目录里检查一次：

```bash
python3 scripts/canonical/configured_imagegen.py probe
```

输出 `"ok":true` 就是通了；它只显示是否可用，不会打印地址和密钥。如果你的 Codex 已经通过兼容接口出图，不需要这一步。

## 参数

总目录接受和单个风格相同的出图参数（`--mode` `--size` `--text` `--locale` `--wallpaper` `--out`），会原样转给每个风格；完整说明见任意一个风格 README 的「参数参考」。另外支持 `--prefs last|edit|new|off|clear`，作用同单个风格：沿用、修改或忽略上次的设置。只记住版式、尺寸、文字方式和语言，不记照片、文案、所选风格和密钥。

## 给维护者

这个仓库同时保存全家族共用的运行规则和维护脚本，每个风格仓库里都有它们的副本。

| 文件 | 用途 |
|---|---|
| `references/soldier-runtime.md` | 所有风格共用的出图规则，同步到每个风格仓库 |
| `references/panel-catalog.md` | 编号目录，供推荐和检索；不是生图提示词 |
| `references/readme-profile-guide.md` | 怎么写一个风格的 `readme-profile.json` |
| `scripts/build_soldier_readme.py` | 从风格档案生成某个风格的五种语言 README、SKILL 描述和 `openai.yaml` |
| `scripts/build_general_readme.py` | 生成本页和风格目录 |
| `scripts/soldier_runtime.py` | 把共用规则和脚本同步到全部风格仓库，并检查 |
| `scripts/readme_ads.py` | 检查风格 README 的广告模块 |
| `scripts/brief_intake.py` | 新建风格前检查原始提示词（只提示，不改写） |
| `scripts/unsplash_sample_sources.py` | 为样张挑选 Unsplash 照片 |

<!-- xxd-general-ads:start -->
## 广告信息｜XXD 付费服务与会员

> **广告与商业信息声明：** 以下二维码、会员与付费服务链接属于小小东的广告信息。是否扫码或购买完全自愿，不影响本项目的访问与使用。


全部 将军总指挥 Skills 已包含在 699 元/年的统一会员权益中，无需单独购买。 [WeChat](https://xiaoxiaodong.pages.dev/assets/wechat-qr.png)

## 知识星球＋成员提示词库＋全部 将军总指挥 Skills 会员 · 699 元/年

[知识星球](https://wx.zsxq.com/group/15554814142882)、[小小东成员提示词库](https://vip.xiaoxiaodong.ai/)与全部 将军总指挥 Skills 会员是同一份会员权益：**一次年费同时开通三项权益，无需重复付费。**开通后可扫描微信二维码，与小小东进行一对一沟通，获得 AI 学习、工具使用和实际项目答疑；同时按需领取成员提示词库兑换码，并加入全部 将军总指挥 Skills 会员权益。
<!-- xxd-general-ads:end -->

## 许可证

**非商用免费，商用必须单独授权。** 本项目（Skill、原始提示词、脚本和文档）采用 [PolyForm Noncommercial 1.0.0](LICENSE)，源码公开，但不属于 OSI 定义的开源软件。

- **免费：** 个人学习和兴趣创作；用自己的照片出图，自己留存或发在个人账号上分享（广告、商单、带货除外）；非商用地修改和转发，须附上 LICENSE。
- **个人商用需要授权：** 接单给客户出图、广告和带货内容、小批量周边、付费课程或社群。一般可以谈，以作者的书面确认为准。
- **机构使用必须签协议：** 公司、工作室、MCN、品牌方等的任何商业使用，包括内部使用，以及集成进 App、网站、SaaS 或 API。
- **不授权：** 转卖、改名或打包重新发布 Skill、提示词或样张。
- 小小东会员不包含商业授权。样张里的原照片版权归各自拍摄者，只作展示。

申请商用：扫码加小小东微信，注明「商用授权」。完整规则和二维码见 [商业授权说明](COMMERCIAL.md)。
