# 踩坑清单 & 质检（QA）

按顺序核对，历史项目在这几条上都栽过。

## A. 写歌词 / content.json

1. **`b_bold` 的键是 1-based 场景号**。写成 0-based 会把高亮串到下一句（历史 bug：`B_BOLD` 键写错导致第 5 句的高亮出现在第 6 句）。改完用 `preview.py png` 核对。
2. **`b_bold` 的值 = 整句 b + `<em>`**，不是只写高亮词。写错会丢字。
3. **`a`/`b` 超 12 字**会横向溢出（`l1/.l2` 是 `nowrap`），字幕条右边被切。宁可删字。
4. **`tts` 里的字母数字混写**（`MU2209`、`T5`、`9C6459`、`1h44`）会被 edge-tts 读得怪或拖长，按 `audio-pipeline.md` 的表改成汉字读音；`a/b` 保持数字显示。
5. 数字必须来自已核验事实；改文案时不要顺手改价格/时间/里程。

## B. 写分幕 build_comic.py

6. **`panels` 数量必须等于 `lines` 数量**（模板有 assert）；增删歌词后同步增删 panels。
7. **叠层顺序不是按代码顺序，是按 z-index**：`disp` 25 会压在 `paper` 20 和 `mwrap` 22 上面；`ribbon` 26、`stamp` 28、`burst` 29、`tag/ep` 30 永远在最上层。想让卡片压住标题是不可能的——把标题 `y` 调高或卡片下移。
8. **`disp` 大数字发黑/糊成一坨**：`fill == stroke` 时模板会切平面无描边（修复过 “07:20” “¥728” 糊成黑块）。巨型数字（≥260px）一律用平面字：`disp("07:20", 290, 130, RED, -1.5, stroke=RED)` 或 `fill=INK, stroke=INK`。
9. **切幕第一帧空窗**：入场延迟全部经 `ts()` 压缩（×0.45）再被 JS ×0.5，`slam` 起始 1.22 倍。若手写 `data-in` 千万别写大值（> 0.4 就会看到空场）；用 helper 默认 `inT`（0.02–0.34）。
10. **机器人举手的指头/手臂被裁**：手臂画在头之后，SVG 需 `overflow:visible`（`.mwrap svg` 与 mascot svg 已设）。别把 mascot 放进 `overflow:hidden` 的 `paper` 里。
11. **机器人的手盖住标题**：机器人 `top < 380px` 时 `bothup/cheer/point` 的手会顶到 `disp`。大机器人放 `top ≥ 540`。
12. **同幕塞太满**（历史上逐幕修过的遮挡）：一张幕 = 1 标题 + 1 纸卡/图标 + 可选机器人 + 1 贴纸 + 可选 1 条 ribbon。出现过的典型事故：
    - 提示卡压住机器人脸 → 卡片下移或机器人换边；
    - 缎带压住纸卡标题条 → 缎带 `y` 放到纸卡上方 20px 外；
    - 两层缎带叠放 → 只留一层；
    - 爆炸贴 “值!” 压在价格卡上 → 删掉或移到角落；
    - 纸卡里又嵌整张 `bridge_scene_svg` / 大飞机 SVG → 错位+裁切，场景 SVG 直接当幕的主视觉，小图标才进卡；
    - 三张编号卡叠在一起 → 用 `block` 分开 x 坐标（370px 宽三列：60/380/700），列间留 20px。
13. **米白底（cream）上的颜色**：`stamp` 自动红框红字；`ribbon` 默认黑底也可，`cls="c"` 白底黑框；图标 `train_svg/taxi_svg/suitcase_svg/bookmark_svg` 是米白件，在米白底上要垫红/黑底块或换 `plane_svg(fill=RED)`；`bridge_scene_svg/island_scene_svg` 只能用在 black 底。
14. **纸卡超出字幕区**：纸卡底边别超过 `y≈1440`；底部 1500–1868 是字幕条（`.lyric` bottom 52px，两行总高约 230px）。
15. **连续两幕同底色**会失去硬切节奏；同底色不连用，红:黑:米白 ≈ 10:7:7。
16. **改完 build_comic.py 一定重跑 `python3 <project>/build_comic.py`**，再 `preview.py`；`comic-video.html` 是生成物。

## C. 出片

17. **渲染前清旧帧**：`render.py` 会自动删 `frames/f*.jpg`；如果手写渲染脚本，旧的长序列残留会让成片尾部多几帧旧画面。
18. **色偏 / 发灰**：ffmpeg 必须带 `-vf "scale=in_range=full:out_range=tv,format=yuv420p"` 与 `-color_range tv -color_primaries bt709 -color_trc bt709 -colorspace bt709`（encode.py 已带）。漏掉 `in_range=full,out_range=tv` 会让全屏 JPEG 的 RGB 全范围直接当有限范围编码 → 对比度发灰/偏暗。
19. **CRF 体积**：79s 竖屏 1080×1920 漫画风：CRF17≈56MB / CRF20≈34MB / CRF22≈26MB。默认 22；想更锐利用 20（仍 < 50MB）。
20. **时长**：`-shortest` 让成片长度 = `mix.wav`（total+0.1s），HTML 末幕 `data-end = total+0.3`，必须保证 `render.py` 的帧数 ≥ `ceil(30*(total+0.3))`（`render.py` 默认 `total+0.30`）。
21. **`-framerate 30 -i frames/f%05d.jpg`** 要求帧从 0 连续编号；`render.py` 输出就是 `f00000.jpg…`。
22. **封面**：`encode.py` 用 `renderAt(2.15)` 截 `<title>-封面.jpg`（q95）。若该幕主视觉还没入场完，传 `--cover-t 2.6`。别用 `t<0.75` 的 intro 画面当封面（除非想要预告海报）。

## D. 终检清单（每项都过一遍）

- [ ] `python3 <project>/build_comic.py` 无 assert、无报错，输出 `wrote … N scenes`
- [ ] `preview/p01..pNN.png` 逐张看：标题不折行不越界、不压卡片、贴纸不盖字、机器人手臂不出框不盖标题、字幕条不溢出、每幕至少 1 个视觉主体
- [ ] `timeline.json`：总时长 60–90s（24 句）或 ≥20s（demo）；每幕 ≥2.5s
- [ ] `encode.py` 打印的 MP4 时长 ≈ total+0.1；six verify 帧颜色正常（红是正红不是砖红）
- [ ] 封面 1080×1920 文字完整
- [ ] 交付：`FileBatchUpload` 上传 mp4 + 封面 → `<RichMediaCard>` 视频单独一张卡、封面单独一张卡（图/视频**不能**同一个 tag）；回复里给出内容结构要点（不贴长文案）；旧视频/旧封面不重复发卡

## E. 参考链接（做“按这个抖音链接的风格”时）

- 用户贴抖音分享文本/链接：先读 `douyin-content-skill`，用 `extract_video` 拿到作品 ASR + 抽帧，归纳：配色、构图、字幕条样式、切幕节奏、口吻；**只提炼风格，不留存、不复刻原作角色/logo/文案/歌曲**。
- 参考视频里的品牌元素（如某软件名、账号名、原创歌曲）禁止出现在成片里；BGM 必须用本 skill 的原创合成 beat。口播声音用 edge-tts 通用音色，不克隆他人声音。