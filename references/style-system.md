# 风格系统：复古波普漫画（risograph 丝网印刷感）

来源：参考抖音 AI 产品千媚《别人的AI在写年终总结，我的AI在写歌骂我》的 MV 风格，提炼为可复用的设计 token。
只学「风格语言」（配色 / 构图 / 字体 / 动效），**不要复刻参考视频的角色、logo、文案、歌词**。

## 1. 色板（三色 + 纸色）

| Token | 值 | 用途 |
|---|---|---|
| RED | `#E3231A` | 主红：红底、强调字、印章边框（米白底时） |
| RED2 | `#B8140D` | 深红备用（极少用，阴影/渐变） |
| CREAM | `#F5E7C6` | 米白：红底/黑底上的主文字、机器人外壳 |
| PAPER | `#FBF1DB` | 纸色：纸卡、l2 字幕条、标签底 |
| INK | `#18130F` | 墨黑：描边、硬阴影、黑底夜色 `#1B1612` |
| BG | `#111` | 舞台外背景（只在浏览器里可见） |

- 全片只有 **红 / 米白 / 黑** 三色 + 纸色；不允许引入第四种彩色（唯一的例外：机器人 `tired` 汗滴 `#BFE7F2`）。
- 纸感：全局 `#grain` 用 SVG feTurbulence 噪点，`opacity .26; mix-blend-mode: multiply`，盖在所有元素之上（z-index 95），让色块像丝网印刷的颗粒。
- 硬阴影：所有卡片/缎带/贴纸用 `box-shadow: 9px 10px 0` 这类**无模糊**偏移（或 `filter: drop-shadow(10px 12px 0 …)`），绝不使用柔和投影。

## 2. 三种底色（每幕交替，相邻两幕不同色）

| 底色 | 背景构成 | 文字/贴纸规则 |
|---|---|---|
| `red`（默认，激昂/结论/数字） | `.rays` 放射光芒（`repeating-conic-gradient` 5°/5° 交替，暗 13% 黑）+ `.halftone` 右上角网点（radial-gradient 点阵 + 径向 mask）+ 噪点 | 大字 CREAM；贴纸用 CREAM 底；印章为米白描边米白字 |
| `black`（夜晚/对比/警示/冷静） | 72px 红色网格（`.bg-black:before` 两条 linear-gradient）+ `.stars` 星星点阵 + 可选 `.moon` + 米白网点 | 大字 CREAM；`.ribbon` 自动反转为米白底黑字；`.ep` 自动变红底 |
| `cream`（纸感/信息卡/清单/备选） | 淡红放射光（9%）+ 红色网点 + 噪点 | 大字 RED；`.stamp` 自动变红框红字；`.ribbon` 用 `cls="c"`（白底黑框）或保持黑底 |

节奏建议（24 幕样例）：`red, black, cream, red, black, red, cream, red, black, cream, red, cream, red, black, cream, red, black, cream, red, black, cream, red, black, red` —— 同一底色不连用，红 10 幕（约 42%），黑 7 幕、米白 7 幕（各约 29%）。

## 3. 版式（1080×1920 竖屏安全网格）

```
y=0     ┌──────────────────────────────┐
y=46    │ [tag 章节标签]      [ep 01/24]│  ← 顶部固定行：tag 左 44px，ep 右 44px，33/29px 900
y=150   │  disp 主标题（150–310px）      │  ← 唯一视觉锚点，≤5 个汉字或 ≤7 个数字/字母
y=430   │  ribbon 副标题（可选 1 条）      │
y=520   │                                │
        │  HERO 区：纸卡 / 图标 / 机器人  │  ← 主视觉占 y 520–1150
        │  （二选一或左右分栏：左机器人右卡）│
y=1150  │  贴纸 burst / stamp（1 个）     │
y=1500  │                                │  ← 留白呼吸区
y=1640  │ ┌──────────────────┐           │
        │ │ l1 黑底字幕条     │           │  ← lyric 区：left/right 50px，bottom 52px
        │ └──────────────────┘           │     l1 64px 黑底米白字 / l2 66px 纸底黑字+红下划线
        │ ┌──────────────────┐           │     两行间距 14px，都是 nowrap
y=1868  └──────────────────────────────┘
```

- **大字 `disp`**：`font-weight: 900; letter-spacing: -0.02em`；估算宽超 1000px 会自动缩字号。汉字数 ≤5、数字/字母串 ≤7（如 `MU2209`、`7h41`）；同时只放 1 个 disp。
- **微倾**：所有元素带一点旋转（`-2° ~ +3°`），营造贴纸手贴感；同屏元素旋转方向尽量相反。
- **每幕最多**：1 个 disp + 1 张纸卡或 1 个图标 SVG + 1 个机器人（可选）+ 1 个贴纸（stamp/burst 二选一）+ 可选 1 条 ribbon。超过这个密度必遮挡。
- **机器人出场克制**：24 幕里出场 6–9 次即可（开场、第一幕、转折、提醒、结尾）；连续两幕不出现在同一侧。

## 4. 组件视觉语法

| 组件 | 视觉 | 用在哪 |
|---|---|---|
| `disp` | 粗黑描边 + 向右下硬阴影的巨型字（或同色无描边平面大字） | 每幕标题 / 大数字 / 时间价格 |
| `ribbon` | 黑底米白字长条，硬阴影，`cls="c"` 变白底黑框 | 一句话副标题、地点、口号 |
| `paper` | 纸色圆角卡 + 6px 黑框 + 13/15px 黑硬阴影 | 信息载体：清单、时刻表、票根、对比条 |
| `stamp` | 双线空心描边「印章」，旋转 -8° | “别贪多”“提前订”“收藏!” |
| `burst` | 28 角爆炸星形贴纸，内嵌 2–4 字 | “稳!”“冲!”“出发!”“就它了!” |
| `pill` | 圆角胶囊标签（`.pillrow`/`.pill`/`.pill.red`） | 三个并列步骤、早晚班、关键词 |
| `.moon` `.stars` `.speed` | 月亮/星星/速度线 | 只用于 black 底夜景与动感 |
| `.bar-track`+`.bar-fill` | 粗描边进度条/对比条 | 时间/价格对比卡 |
| mascot | CRT 显示器头机器人：米白壳、黑屏脸、红领带、粗黑描边 11–13px | 全片吉祥物；`mood`：smug/shout/wow/tired/happy/angry/think，`arms`：down/point/bothup/cheer/shrug/hip |

## 5. 字体

- 唯一字体：**Noto Sans SC 可变字重**（`fonts/NotoSansSC-VF.ttf`，@font-face `font-weight:100 900`），实际只用 900。
- 下载地址（OFL，17 MB）：`https://github.com/notofonts/noto-cjk/raw/main/Sans/Variable/TTF/Subset/NotoSansSC-VF.ttf`
- 没有该字体时会回退到 PingFang SC，没有 900 字重，标题张力会丢一半——**必须装上**。`init_project.py` 会自动从本机已有项目里找并复制。

## 6. 动效（全部由 JS 的 `animate(sc, lt)` 驱动，lt = 幕内秒）

| `data-anim` | 入场 | 说明 |
|---|---|---|
| `pop` | 0.5→1 弹性放大（easeBack） | 纸卡、l2 字幕条、次要元素 |
| `slam` | 1.22→1 砸下（easeOut） | disp 大字、stamp、burst |
| `slap` | 1.3→1 拍上 | tag / ep 角标 |
| `rise` | 上移 56px 淡入 | 机器人、图标 |
| `slideL` / `slideR` | 左右 170px 滑入 | ribbon、l1 字幕条 |

- 入场延迟：辅助函数内部已做 `ts(v)=v*0.45` 压缩；JS 又做 `inT*0.5`、`dur*0.9`。所以 `inT=0.34` 实际约 0.17s 入场、0.23s 完成——保证切幕第一帧就有主标题，0.5s 内全元素到位。
- 持续动效：`data-bob="相位"` 上下浮动 ±7px + 微旋；`.rays` 每帧旋转 `lt*2.2°`；`data-pulse` 脉冲缩放（节拍 0.625s = 96BPM 的十六分×… 固定值即可）。
- 切幕：硬切，无转场；`renderAt(t)` 只显示 `t∈[start,end)` 的那一幕；`t < 第一幕 start` 显示 intro 海报。

## 7. 封面

- `encode.py` 自动生成：`renderAt(2.15)`（第 1 幕入场动作走完、字幕条已出现、`ep` 还是 `01/24`）截 1080×1920 JPEG q95。
- 若第一幕主视觉在 2.15s 还没完全落位，调 `--cover-t`。不要用 `t<0.75`（intro 海报），除非想单独做一张“GO!”预告封面。