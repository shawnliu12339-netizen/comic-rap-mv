# 组件 API 速查（assets/template/build_comic.py 内置）

所有 helper 都已在模板里实现，写分幕时**只写 `panels.append(...)`**，不重复造轮子。
层叠顺序：rays 1 → 月亮/星星 2 → halftone 3 → 主体 SVG 6–10 → paper 20 → mwrap/block 22 → disp 25 → ribbon 26 → stamp 28 → burst 29 → tag/ep 30 → lyric 40 → grain 95。

## 1. 文字

### `disp(text, size, y, fill=CREAM, rot=-1.5, inT=-0.02, stroke=INK)`
- 巨型标题（z 25，`left:0;width:1080`，居中）。估算宽度 `tw*size > 1000` 时自动缩字号（ASCII≈0.62，空格/逗号≈0.26，`→·+`≈0.78，汉字 1.0，中文标点 0.56）。
- `fill == stroke` 时输出**平面无描边大字**：如米白底 `disp("7h41", 300, 130, RED)`（fill 和 stroke 默认都是… 注意默认 stroke=INK，所以平面红字要写 `fill=RED, stroke=RED`）。
- 描边大字例如红底 `disp("去南澳岛！", 190, 150, CREAM, -2)`。
- 带 `data-anim="slam"`，切幕立刻砸下。每幕最多 1 个；`y` 常用 128–180。

### `ribbon(text, x, y, w, rot=-1.5, inT=0.16, size=56, cls="", anim="slideL")`
- 黑底米白字横幅（z 26，`nowrap`）；`cls="c"` → 纸色底 + 黑框；黑底幕自动反转为米白底。常放 `y≈420–530`，`w≈860–940` 居中：`x≈(1080-w)/2`。字号 44–58。

### `stamp(text, x, y, rot=-8, size=76, inT=0.34)`
- 空心印章（z 28，`slam`）。红/黑底为米白框米白字；米白底为红框红字。文字 2–4 字最佳（“别贪多”“提前订”“收藏！”）。放在主体侧下方空位，不要压住纸卡里的字。

### `burst(text, x, y, w=280, rot=-8, inT=0.32, fill=CREAM, color=INK)`
- 28 角爆炸贴纸（z 29，`slam`）。文字 ≤4 字（字号按 2/3/4 字自动 25/20/16）。`w` 220–280。同幕不要和 stamp 叠在一起。

### `.pillrow` / `.pill`（HTML，不是 helper）
```python
f'<div class="pillrow" style="left:90px;top:1250px;"><div class="pill">早班 07:20</div><div class="pill red">午班 12:45</div></div>'
```
胶囊标签 68px 高、36px 字。适合 2–3 个并列项。

## 2. 容器

### `paper(x, y, w, h, inner, rot=0, inT=0.10, anim="pop", style="", cls="")`
- 纸卡（z 20，纸色底、6px 黑框、圆角 8、13/15px 硬阴影、`overflow:hidden`）。
- `inner` 是自由 HTML：标题条（红底米白字 44px 居中 + `border-bottom:6px solid INK`）+ 内容区（`padding` 或绝对定位）。卡内常用字号：条目标题 40–50px/900，注释 28–32px。
- `h` 按内容给足（宁可略大 20–40px），卡片太高会压住字幕区（y ≤ 1450 安全）。

### `block(x, y, w, h, inner, rot=0, inT=0.1, anim="pop", style="", cls="")`
- 任意绝对定位容器（z 22），用于自定义组合（比如编号三连卡、对比条）。`inner` 里用 flex 排版。

### `mwrap(mood, arms, left, top, w=380, inT=0.08, phase=0.0, flip=False)`
- 机器人包装器（z 22，`rise` 入场 + `data-bob` 浮动，硬阴影由 `filter: drop-shadow` 提供）。
- **机器人原始 SVG**：`mascot(mood, arms, w=380)`，viewBox `0 0 460 630`，高 ≈ w×1.37。
  - `mood`：`smug`（挑眉笑，默认/得意）、`shout`（张嘴喊，结论/否定）、`wow`（哇，数字惊喜）、`tired`（疲惫+汗滴，晚班/劝退）、`happy`（眯眼笑，CTA）、`angry`（怒，吐槽）、`think`（思考）。
  - `arms`：`down`、`point`（右手指向右方，适合 “看这张卡”）、`bothup`（双手高举）、`cheer`（欢呼）、`shrug`（摊手）、`hip`（叉腰）。
  - 常用 `w=360–440`；`top` 约 540–760（大机器人）或 700–1100（小机器人）。`flip=True` 水平翻转（指左）。给同屏两个机器人不同 `phase` 错开浮动节奏。
  - 手臂画在头之后且允许 `overflow:visible` 溢出画布；机器人离顶部 < 380px 时举手可能盖住标题，用 `preview` 检查。

## 3. 图标 / 场景 SVG（直接当字符串拼进 body）

| 函数 | viewBox | 建议宽度 | 颜色/说明 |
|---|---|---|---|
| `plane_svg(w=220, style="", fill=CREAM, rot=0)` | 200×200 | 200–280 | 纸飞机；fill 可换 RED/INK（红底上用 CREAM 或 RED 都行，红底红飞机要垫米白圆） |
| `suitcase_svg(w=180, style="")` | 160×200 | 180–240 | 红行李箱（固定红/米白） |
| `bookmark_svg(w=320, style="")` | 200×240 | 260–360 | 红书签（固定红/米白）——CTA 幕专用 |
| `sun_svg(w=260, style="", fill=CREAM)` | 200×200 | 220–300 | 太阳，fill 可换 |
| `taxi_svg(w=860, style="")` | 460×250 | 760–880 | TAXI 出租车（固定米白车身+红顶灯） |
| `train_svg(w=920, style="")` | 920×400 | 860–940 | 高铁列车（固定米白+红） |
| `calendar_svg(w=430, style="")` | 400×440 | 380–460 | 日历，**写死“12 月 / 31”**，换日期改源码里的 `<text>` |
| `phone_svg(w=220, style="")` | 220×420 | 200–260 | 手机，**写死“已订”**，换字改源码 |
| `bridge_scene_svg(w=1020, style="")` | 960×420 | 960–1040 | 夜景跨海大桥（米白描边+深棕陆地），**只放 black 底** |
| `island_scene_svg(w=1000, style="")` | 960×540 | 960–1040 | 夜景海岛灯塔（同上），**只放 black 底** |

- 图标放进纸卡时，图标自带 `width`，卡内用 `display:flex;justify-content:center` 或直接给 `<div style="padding:20px 0 0;text-align:center;">`。
- 不要在纸卡或机器人里再塞一整张 `bridge_scene_svg` 场景（嵌套大 SVG 会错位/裁切）；场景 SVG 直接放在 scene body 里当主视觉。

## 4. 纯 CSS 装饰类（写进 body 的 div）

| 类 | 用法 | 说明 |
|---|---|---|
| `.rays` | 自动由 `build_scene` 加在顶部 | 无需手写；需要覆盖样式时才写 `style="z-index:1"` |
| `.halftone` | 自动 | 同上 |
| `.moon` | `<div class="moon" style="left:830px;top:120px;width:120px;height:120px;"></div>` | 仅在 black 底；月牙（内阴影挖缺） |
| `.stars` | `<div class="stars"></div>` | 仅 black 底；也可由 `build_scene` 时手动加 |
| `.speed` | `<div class="speed" style="left:0;top:900px;width:300px;"></div>` | 速度线，动态幕点缀 |
| `.bar-label` `.bar-track` `.bar-fill`（`.dark`） | 对比条：`<div style="width:100%"><div class="rowline"><span class="bar-label">主路线 7h41</span><span class="bar-label">¥728</span></div><div class="bar-track"><div class="bar-fill" style="width:54%"></div></div></div>` | 时间/价格对比卡（见 example 第 16 幕） |
| `.l2` 独立使用 | `<div class="l2" ...style="position:absolute;left:60px;bottom:70px;font-size:66px;">…</div>` | 卡片底部的自定义结尾字幕条（intro 用） |

## 5. 场景装配

### `build_scene(i, bg, tag, body)`（由模板主循环调用，不用自己改）
自动加 `.rays`、`.halftone`、左上 `tag`（章节标签，如 `STEP 1 · 到机场`）、右上 `ep`（`01/24` 自动编号）、底部 `lyric_html(sc)`（l1=`a`，l2=`b`）。最后一幕 `data-end = total+0.3`。

### `lyric_html(sc, b_html=None)` 
生成底部两条字幕。**高亮**：在 `content.json` 的 `"b_bold": {"场景号(1-based)": "带 <em> 的整句 b"}` 里写整句 b（要用 `<em>…</em>` 包住要加红色下划线的词）。模板构建时按 1-based 编号替换。

### `panels`
```python
panels.append(("red", "STEP 1 · 到机场", (
    disp("4 → 14", 310, 128, RED, -1.6, stroke=RED) +
    ribbon("地铁直达机场", 330, 530, 420, rot=-1, size=54, cls="c") +
    paper(64, 650, 952, 450, ( ... ), rot=0, inT=0.12) +
    burst("稳!", 760, 1180, w=230, rot=8, inT=0.34)
)))
```
- `panels` 数量必须 == `content.json` 的 `lines` 数量（模板会 assert 报错）。
- 拼接用 `+`；f-string 里引用 `{CREAM} {RED} {INK} {PAPER}`；内联样式里的 `{RED}` 等是 Python f-string 插值。
- 元素想手动控制入场：写 `data-anim="pop" data-in="0.2" data-rot="3" data-dur="0.28"`（`data-in` 已按 ts 压缩过一次，再写大一点没关系，JS 会再 ×0.5）。

## 6. 输出

模板末尾写 `comic-video.html`（单文件，所有 CSS/JS 内联，字体走相对路径 `fonts/NotoSansSC-VF.ttf`，可用 `COMIC_FONT_URL` 覆盖）。页面暴露 `window.renderAt(t)`（秒），`<project>/scripts/render.py` 逐帧调用它截图。**不要改 JS 的 `renderAt/animate/apply`**，除非要新增 `data-anim` 类型。