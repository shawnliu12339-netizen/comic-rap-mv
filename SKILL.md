---
name: comic-rap-mv
description: 把路线、攻略、清单或观点文案做成“复古波普漫画 + 说唱/顺口溜”竖版短视频（1080×1920、30fps、红/米白/黑三色丝网印刷风、CRT 机器人吉祥物、24 幕硬切、双行大字字幕条、原创 96BPM Funk BGM + SFX、说唱男声）。当用户要求“按这个抖音链接的风格做视频”“做成漫画风/波普风说唱 MV”“做成顺口溜/说唱讲解视频”“把这条路线/攻略做成漫画视频”，或显式调用 $comic-rap-mv 时使用。
---

# Comic Rap MV（复古波普漫画说唱短视频）

一句话：**歌词 → 逐句 TTS → 96BPM 节拍 + 混音 → 24 幕 HTML/SVG 漫画分幕 → Playwright 逐帧截图 → ffmpeg 成片 + 封面**。全流程 10 分钟内出片，无需 GPU、无需视频生成模型。

- 仓库：https://github.com/shawnliu12339-netizen/comic-rap-mv （把本文件夹放进 skills 目录即可调用 `$comic-rap-mv`）
- 下文 `<skill>` = 本 skill 目录（`.../.user_skills/comic-rap-mv`），`<project>` = 本次成片的工作目录（放在项目目录下，例如 `./video-comic`）。

## 产出物

| 文件 | 说明 |
|---|---|
| `<project>/<title>.mp4` | 成片：1080×1920、30fps、H.264 High yuv420p (tv/bt709) + AAC 192k/48k 立体声、faststart |
| `<project>/<title>-封面.jpg` | 1080×1920 封面（第 1 幕入场后定格） |

两件都交付：`FileBatchUpload` 上传 → 视频用一张 `<RichMediaCard>`、封面单独一张 `<RichMediaCard>`（图与视频不同 tag）。

## 环境依赖

| 用途 | 需要 | 本机默认 |
|---|---|---|
| TTS（只有这一步用 edge_tts） | 带 `edge_tts` + `numpy` 的 python | `/Users/liu/Desktop/升学/xian-zhongkao-video/.venv-edge/bin/python`（或设 `EDGE_PY`）；不存在时 `python3 -m venv .venv-edge && .venv-edge/bin/pip install edge-tts numpy` |
| 其余脚本（make_audio/build/preview/render/encode） | 系统 `python3` + `numpy` + `playwright` | 系统 python3 |
| 截图 | Chrome / Chromium（脚本自动探测，可设 `CHROME`） | 本机 Google Chrome |
| 编码 | ffmpeg | `~/.local/bin/ffmpeg` 或 PATH；可设 `FFMPEG` |
| 字体 | NotoSansSC 可变字重 900（OFL，17MB，**不在 skill 里**） | `init_project.py` 会自动从本机已有项目复制；找不到会打印 curl 下载命令 |

## 工作流

### Step 0 · 定内容与事实
- 若用户给的是**参考视频链接**（如抖音分享文本）：先读 `douyin-content-skill` 并用 `extract_video` 拿 ASR + 抽帧，归纳风格要素（配色/构图/字幕条/节奏/口吻）；**只学风格，不复刻原作角色、logo、文案、歌曲**。
- 写词前把事实钉死：时间、价格、里程、车次、航站楼只能来自用户原文或已核验查询结果，**不得编造或“顺手改”数字**。检查口播读音（数字/字母型号在 `tts` 字段里改写，见 `references/audio-pipeline.md`）。

### Step 1 · 起项目
```bash
python3 <skill>/scripts/init_project.py <project>
```
生成 `content.json`（3 句 demo）、`build_comic.py`（3 幕 demo，与 demo 歌词一一对应）、`fonts/NotoSansSC-VF.ttf` 和 `audio/ preview/ frames/ verify/`。**demo 开箱即可全流程跑通**——建议先跑一遍 demo 确认环境（tts→audio→build→preview），再改内容。

### Step 2 · 写歌词 `content.json`
- 20–24 句（60–90s），每句 `a`（铺陈/提问）+ `b`（落点/数字/反差），**各 ≤ 12 字符**；`tts` 写读音汉字版；`rate` +14%~+18%。
- `b_bold`：`{"场景号(1-based)": "整句 b，用 <em>…</em> 包住 2–6 字高亮"}`，全片 8–12 处。
- `sfx`：`{"dings": […], "thuds": […], "crash_scenes": ["last"]}`（1-based 场景号）。
- `title` 决定成片文件名；`cover_title/cover_sub/cover_foot` 只影响模板 intro（示例工程用自己的 intro）。
- 写法、结构模板、TTS 读音对照表：`references/audio-pipeline.md`。

### Step 3 · 配音 + 节拍
```bash
$EDGE_PY <skill>/scripts/tts.py <project>          # → audio/l01….wav + audio/lines.json（词级时间戳）
python3   <skill>/scripts/make_audio.py <project>  # → audio/timeline.json + audio/mix.wav + voice.wav
```
看输出：`total X s | scenes N`、`voice rms ≈ −18~−16 dB`、`peak 0.75–0.98`。

### Step 4 · 写分幕 `build_comic.py`
- 打开 `<project>/build_comic.py`：CSS、`disp/mascot/mwrap/paper/ribbon/stamp/burst/block`、图标 SVG、`build_scene`、JS 全部现成，**只改 `panels` 列表**（每句歌词一幕，底色 `red/black/cream` 交替不连用）。
- 每幕结构：`disp` 大标题（≤5 汉字或 ≤7 数字/字母，唯一锚点）+ 1 个主视觉（`paper` 纸卡 或 图标 SVG 或 `mwrap` 机器人）+ 可选 1 条 `ribbon` + 1 个 `stamp`/`burst` 贴纸 + 顶部 `tag` 章节标签。
- API 细节：`references/components.md`；美学参数（色板/版式/动效）：`references/style-system.md`；**完整 24 幕样例**：`<skill>/assets/example-nanao/panels.py`（南澳岛路线篇的 24 段 `panels.append(...)`，整段替换模板 panels 段即可；路线/清单类主题可直接参考其分幕套路）。
- 构建：`python3 <project>/build_comic.py` → `<project>/comic-video.html`。

### Step 5 · 逐幕质检（必做）
```bash
python3 <skill>/scripts/preview.py <project>        # → preview/p01..pNN.png（也可只出指定幕：preview.py <project> 1 5 9）
```
**逐张 Read 图片看**：标题不越界/不压卡、贴纸不盖字、机器人手臂不出框不盖标题、纸卡不压字幕条、字幕不溢出。对照 `references/pitfalls.md` 的清单修，再重复 build → preview，直到干净。

### Step 6 · 渲染 + 编码 + 封面
```bash
python3 <skill>/scripts/render.py <project>   # frames/f00000.jpg…（约 0.04s/帧，2400 帧 ≈ 100s）
python3 <skill>/scripts/encode.py <project>   # MP4 + 封面 + verify/v_*.jpg（6 帧）
```
用 Read 看 `verify/` 里 2–3 张图确认颜色/内容正常（红要正红不发灰）。可选 `--crf 20`（更大更锐）、`--cover-t 2.6`（封面定格时间）。

### Step 7 · 交付
`FileBatchUpload` 上传 mp4 与封面 → 最终回复：先一句话结论 + 内容结构要点（每段讲什么），再视频卡片、再封面卡片；不贴长文案、不复述路径。

## 硬规则

1. 数字/事实零编造；改歌词时不得改动已核验的时间、价格、里程、车次。
2. 歌词 `a/b` ≤ 12 字符；`tts` 字段按读音表改写字母数字。
3. `b_bold` 键是 **1-based**，值必须是整句 `b`（含 `<em>`）。
4. 巨型数字（≥260px）用平面字 `fill=RED, stroke=RED`（同色）；不要给大数字加粗描边。
5. 每幕视觉元素不超过：1 disp + 1 纸卡/图标 +（可选）1 机器人 + 1 贴纸 +（可选）1 ribbon。
6. `bridge_scene_svg` / `island_scene_svg` 只用于 `black` 底；米白底不用米白件图标。
7. 成片 ffmpeg 必须带 `scale=in_range=full:out_range=tv,format=yuv420p` + bt709 标签（`encode.py` 已内置）。
8. 不引用参考视频的品牌、角色、原创歌曲；BGM 只用本 skill 内置的原创合成 beat。
9. 交付前必须看过 `preview/` 每幕与 `verify/` 帧。

## 文件索引

| 路径 | 内容 |
|---|---|
| `scripts/init_project.py` | 起项目（复制模板、找字体） |
| `scripts/tts.py` | 逐句 edge-tts + 词级时间戳 + 静音裁剪（用带 edge_tts 的 python 跑） |
| `scripts/make_audio.py` | 96BPM 网格时间轴 + 原创 Funk BGM + SFX + 混音 |
| `scripts/preview.py` / `render.py` / `encode.py` | 静帧质检 / 逐帧渲染 / ffmpeg 编码 + 封面 + verify 帧 |
| `scripts/_browser.py` | Chrome 探测与 Playwright 启动（共用） |
| `assets/template/` | `build_comic.py`（3 幕 demo）+ `content.json`（3 句 demo） |
| `assets/example-nanao/` | 南澳岛 24 幕样例：`panels.py`（24 幕 panels 片段）+ `content.json`（24 句歌词 / b_bold / sfx） |
| `references/style-system.md` | 色板、三种底色、1080×1920 版式、组件视觉、字体、动效、封面 |
| `references/components.md` | 每个 helper / 图标 / CSS 类 / `panels` / `b_bold` 的签名与用法 |
| `references/audio-pipeline.md` | 歌词写法、TTS 读音对照、时间轴公式、BGM 编排、SFX、电平 |
| `references/pitfalls.md` | 踩坑清单 + 终检 checklist + 参考链接处理 |