# 示例：西安 → 南澳岛 路线篇的 24 幕 panels（与 ../example-nanao/content.json 的 24 句歌词一一对应）
# 用法：整段替换模板 build_comic.py 中 “# ---------------- scenes ----------------” 到 “def build_scene” 之前的 panels 部分，
#       把 assets/example-nanao/content.json 拷成项目 content.json，再按流程跑 tts → make_audio → build → preview。
# 说明：该样例的 intro 仍用模板通用 intro（cover_title/cover_sub/cover_foot 已写在 content.json 里）。
# 需要与原片一致的定制 intro 时，把模板 intro 里的 tag / ribbon 文案改成 “西安出发 · 2026 跨年” / “最方便路线 · 漫画版”，
# 底部条改成 “西安 → 南澳岛 · 收藏这条！” 即可（其余 mascot / plane / suitcase / burst 完全同模板）。

# ---------------- scenes ----------------
panels = []

# 1 HOOK
panels.append(("red", "西安出发 · 2026 跨年", (
    disp("去南澳岛！", 190, 150, CREAM, -2) +
    ribbon("西安出发 · 最方便路线", 70, 420, 940, rot=-2, inT=0.18, size=54) +
    f'<div class="rays" style="z-index:1"></div>'
    f'<div style="position:absolute;left:600px;top:520px;width:370px;height:370px;border-radius:50%;background:{CREAM};border:10px solid {INK};z-index:6;"></div>'
    + mwrap("smug", "point", 44, 548, w=440, phase=0.4) +
    f'<div data-anim="rise" data-in="0.26" data-rot="0" style="position:absolute;left:640px;top:620px;z-index:23;width:260px;" data-bob="1.4">{plane_svg(260, fill=RED, rot=-14)}</div>' +
    f'<div class="mwrap" data-anim="rise" data-in="0.24" data-rot="0" style="left:360px;top:1110px;width:230px;"><div data-bob="2.2">{suitcase_svg(230)}</div></div>' +
    burst("出发!", 748, 1010, w=250, rot=9, inT=0.34)
)))

# 2 ANSWER
panels.append(("black", "听我的 · 别折腾", (
    disp("别折腾！", 200, 150, CREAM, -1.5) +
    mwrap("shout", "bothup", 72, 660, w=420, phase=0.0) +
    paper(520, 540, 490, 590, (
        f'<div style="background:{RED};color:{CREAM};font-size:44px;font-weight:900;text-align:center;padding:14px 0 18px;border-bottom:6px solid {INK};">最优解</div>'
        f'<div style="display:flex;flex-direction:column;align-items:center;padding-top:20px;">'
        + plane_svg(210, fill=RED, rot=-8) +
        f'<div style="font-size:132px;font-weight:900;line-height:1;color:{INK};letter-spacing:.02em;margin-top:6px;">直飞</div>'
        f'<div style="font-size:46px;font-weight:900;color:{RED};margin-top:8px;letter-spacing:.12em;">不中转 · 最省事</div></div>'
    ), rot=3.2, inT=0.12) +
    burst("稳!", 380, 1240, w=220, rot=-9, inT=0.36) +
    '<div class="moon" style="left:830px;top:120px;width:120px;height:120px;"></div>'
)))

# 3 METRO 4 -> 14
panels.append(("cream", "STEP 1 · 到机场", (
    disp("4 → 14", 310, 128, RED, -1.6) +
    ribbon("地铁直达机场", 330, 530, 420, rot=-1, inT=0.18, size=54, cls="c") +
    paper(64, 650, 952, 450, (
        f'<div style="padding:26px 34px 0;font-size:34px;font-weight:900;color:{RED};letter-spacing:.1em;">METRO · 地铁换乘</div>'
        f'<div style="position:absolute;left:96px;right:96px;top:196px;height:16px;background:{INK};border-radius:16px;"></div>'
        f'<div style="position:absolute;left:96px;right:96px;top:196px;height:16px;width:55%;background:{RED};border-radius:16px;"></div>'
        f'<div style="position:absolute;left:74px;top:132px;width:120px;height:120px;border-radius:50%;background:{RED};border:7px solid {INK};display:flex;align-items:center;justify-content:center;font-size:60px;font-weight:900;color:{CREAM};">4</div>'
        f'<div style="position:absolute;left:398px;top:118px;width:150px;height:150px;border-radius:50%;background:{CREAM};border:7px solid {INK};display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:34px;font-weight:900;line-height:1.1;">西安北<br><span style="color:{RED};font-size:29px;">站内换乘</span></div>'
        f'<div style="position:absolute;left:790px;top:128px;width:126px;height:126px;border-radius:50%;background:{CREAM};border:7px solid {INK};display:flex;align-items:center;justify-content:center;font-size:58px;font-weight:900;color:{INK};">14</div>'
        f'<div style="position:absolute;left:74px;top:292px;width:190px;text-align:center;font-size:34px;font-weight:900;">4 号线</div>'
        f'<div style="position:absolute;left:74px;top:336px;width:190px;text-align:center;font-size:26px;font-weight:600;color:rgba(24,19,15,.62);">市区上车</div>'
        f'<div style="position:absolute;left:378px;top:292px;width:190px;text-align:center;font-size:30px;font-weight:900;line-height:1.2;">往机场方向</div>'
        f'<div style="position:absolute;left:768px;top:292px;width:170px;text-align:center;font-size:34px;font-weight:900;">14 号线</div>'
        f'<div style="position:absolute;left:768px;top:336px;width:170px;text-align:center;font-size:26px;font-weight:600;color:rgba(24,19,15,.62);">直达机场</div>'
    ), rot=-1.2, inT=0.12) +
    paper(64, 1150, 620, 150, (
        f'<div style="padding:20px 28px;font-size:34px;font-weight:900;line-height:1.3;">西安北站内换乘，跟着指示牌走<br>'
        f'<span style="font-size:29px;font-weight:700;color:{RED};">抬头看「机场方向」就对了</span></div>'
    ), rot=1.2, inT=0.24) +
    mwrap("smug", "point", 676, 1024, w=330, phase=1.2) +
    f'<div class="mwrap" data-anim="rise" data-in="0.28" data-rot="0" style="left:120px;top:1320px;width:190px;"><div data-bob="2.4">{suitcase_svg(190)}</div></div>'
)))

# 4 T5
panels.append(("red", "STEP 1 · 机场下车", (
    disp("T5 下！", 310, 120, CREAM, 1.8) +
    mwrap("shout", "point", 48, 492, w=400, phase=0.6, flip=True) +
    paper(566, 520, 430, 330, (
        f'<div style="background:{INK};color:{CREAM};font-size:42px;font-weight:900;text-align:center;padding:12px 0 16px;">14 号线</div>'
        f'<div style="text-align:center;padding-top:16px;font-size:74px;font-weight:900;letter-spacing:.01em;">机场(T5)</div>'
        f'<div style="text-align:center;margin-top:6px;font-size:34px;font-weight:800;color:{RED};">这站下车 ↓</div>'
    ), rot=3.5, inT=0.12) +
    stamp("别下错!", 560, 880, rot=-7, size=80) +
    paper(70, 1046, 940, 280, (
        f'<div style="padding:32px 200px 0 36px;font-size:44px;font-weight:900;line-height:1.35;">东航 MU2209 在 <span style="color:{RED};">T5</span> 航站楼<br>'
        f'<span style="font-size:32px;font-weight:700;color:rgba(24,19,15,.72);">T1 / T2 / T3 请在「机场西」站下车</span></div>'
        f'<div style="position:absolute;right:26px;top:62px;width:140px;height:140px;border-radius:50%;background:{RED};border:7px solid {INK};display:flex;align-items:center;justify-content:center;font-size:66px;font-weight:900;color:{CREAM};">T5</div>'
    ), rot=-1.2, inT=0.22) +
    ribbon("地铁 14 号线「机场(T5)」站", 70, 1360, 940, rot=0.5, inT=0.3, size=40)
)))

# 5 FLIGHT MU2209
panels.append(("black", "STEP 2 · 直飞潮汕", (
    disp("MU2209", 200, 136, CREAM, -1.4) +
    paper(64, 430, 952, 620, (
        f'<div style="display:flex;justify-content:space-between;align-items:center;padding:24px 34px 16px;border-bottom:5px dashed rgba(24,19,15,.35);">'
        f'<div style="font-size:36px;font-weight:900;letter-spacing:.06em;">登机牌 · 东方航空</div>'
        f'<div style="background:{RED};color:{CREAM};border:5px solid {INK};font-size:32px;font-weight:900;padding:4px 20px 8px;transform:rotate(3deg);">直飞</div></div>'
        f'<div style="display:flex;justify-content:space-between;align-items:center;padding:34px 40px 0;">'
        f'<div><div style="font-size:46px;font-weight:900;">西安 <span style="font-size:30px;color:rgba(24,19,15,.6);">XIY</span></div>'
        f'<div style="font-size:130px;font-weight:900;line-height:1.02;letter-spacing:-.03em;">20:00</div>'
        f'<div style="font-size:32px;font-weight:700;margin-top:8px;">咸阳机场 T5</div></div>'
        f'<div style="text-align:center;flex:1;"><div style="font-size:30px;font-weight:900;color:{RED};letter-spacing:.1em;">直飞 2h55</div>'
        f'<div style="height:5px;border-top:5px dashed {INK};margin:16px 20px;"></div>{plane_svg(110, fill=RED, rot=0, style="margin:0 auto;")}</div>'
        f'<div style="text-align:right;"><div style="font-size:46px;font-weight:900;">揭阳 <span style="font-size:30px;color:rgba(24,19,15,.6);">SWA</span></div>'
        f'<div style="font-size:130px;font-weight:900;line-height:1.02;letter-spacing:-.03em;color:{RED};">22:55</div>'
        f'<div style="font-size:32px;font-weight:700;margin-top:8px;">揭阳潮汕机场</div></div></div>'
        f'<div style="display:flex;justify-content:space-between;align-items:flex-end;padding:26px 40px 0;margin-top:22px;border-top:5px dashed rgba(24,19,15,.35);">'
        f'<div style="font-size:54px;font-weight:900;color:{RED};">票价约 ¥500</div>'
        f'<div style="height:46px;width:210px;background:repeating-linear-gradient(90deg,{INK} 0 5px,transparent 5px 11px);opacity:.85;"></div></div>'
    ), rot=-2.2, inT=0.12) +
    paper(72, 1108, 590, 150, (
        f'<div style="padding:22px 28px;font-size:38px;font-weight:900;line-height:1.3;">晚上八点起飞<br><span style="font-size:32px;color:{RED};">十点五十五落地，刚好睡觉</span></div>'
    ), rot=1.4, inT=0.24) +
    mwrap("wow", "shrug", 690, 1074, w=330, phase=0.8) +
    '<div class="moon" style="left:880px;top:120px;width:96px;height:96px;"></div><div class="stars"></div>'
)))

# 6 2h55
panels.append(("red", "直飞 · 不中转", (
    disp("2h55", 380, 140, CREAM, -2.2) +
    ribbon("直飞不中转", 330, 618, 420, rot=-1.2, inT=0.18, size=56) +
    paper(70, 744, 940, 300, (
        f'<div style="display:flex;align-items:center;justify-content:space-between;padding:24px 40px 0;font-size:42px;font-weight:900;">'
        f'<span>西安 <span style="font-size:28px;color:rgba(24,19,15,.6);">XIY</span></span>'
        f'<span style="color:{RED};font-size:32px;">直飞 · 2 小时 55 分</span>'
        f'<span>揭阳 <span style="font-size:28px;color:rgba(24,19,15,.6);">SWA</span></span></div>'
        f'<div style="position:relative;margin:30px 56px 0;border-top:8px dashed {INK};height:0;"></div>'
        f'<div style="position:absolute;left:470px;top:118px;">{plane_svg(120, fill=RED, rot=0)}</div>'
    ), rot=1.2, inT=0.12) +
    paper(540, 1026, 470, 170, (
        f'<div style="padding:20px 28px;font-size:44px;font-weight:900;line-height:1.2;">22:55 落地<br><span style="font-size:32px;font-weight:700;color:{RED};">十点五十五，别记错</span></div>'
    ), rot=-2, inT=0.22) +
    mwrap("happy", "cheer", 70, 1058, w=380, phase=0.2) +
    burst("快!", 800, 1230, w=200, rot=8, inT=0.36)
)))

# 7 PRICE 500
panels.append(("cream", "票价 · 约五百", (
    disp("¥500", 410, 132, RED, -2) +
    ribbon("票价约 · 直飞不中转", 260, 588, 560, rot=1.2, inT=0.18, size=50, cls="c") +
    paper(70, 710, 940, 360, (
        f'<div style="display:flex;justify-content:space-between;align-items:center;padding:26px 34px 0;">'
        f'<div style="font-size:54px;font-weight:900;">MU2209</div>'
        f'<div style="font-size:34px;font-weight:800;color:{RED};letter-spacing:.08em;">东方航空 · 直飞</div></div>'
        f'<div style="display:flex;justify-content:space-between;align-items:center;padding:18px 34px 0;">'
        f'<div style="font-size:46px;font-weight:900;">西安 20:00</div>'
        f'<div style="font-size:40px;font-weight:900;color:{RED};">→</div>'
        f'<div style="font-size:46px;font-weight:900;">揭阳潮汕 22:55</div></div>'
        f'<div style="position:absolute;left:34px;right:34px;bottom:30px;height:46px;background:repeating-linear-gradient(90deg,{INK} 0 6px,transparent 6px 14px);"></div>'
    ), rot=1.6, inT=0.12) +
    stamp("真省心!", 610, 1060, rot=-8, size=88) +
    mwrap("smug", "point", 88, 1080, w=370, phase=0.9)
)))

# 8 TAXI
panels.append(("red", "STEP 3 · 上岛", (
    disp("落地就打车！", 170, 138, CREAM, -1.6) +
    f'<div class="speed" style="left:40px;top:560px;width:180px;"></div>'
    f'<div class="speed" style="left:70px;top:640px;width:250px;"></div>'
    f'<div class="speed" style="left:20px;top:700px;width:130px;"></div>'
    f'<div data-anim="slideL" data-in="0.06" data-rot="0" data-dur="0.4" style="position:absolute;left:90px;top:560px;z-index:21;width:900px;">{taxi_svg(900)}</div>' +
    paper(70, 1030, 640, 190, (
        f'<div style="padding:22px 30px;font-size:46px;font-weight:900;line-height:1.25;">出租车 / 网约车 / 包车<br>'
        f'<span style="font-size:32px;color:{RED};">提前约好包车，落地直接走</span></div>'
    ), rot=-1.6, inT=0.22) +
    disp("73.4km", 170, 1244, CREAM, 1.6, inT=0.26) +
    burst("上岛!", 764, 1016, w=220, rot=-7, inT=0.38)
)))

# 9 BRIDGE 1h44
panels.append(("black", "跨海进岛 · 南澳大桥", (
    disp("南澳大桥", 196, 132, CREAM, -1.4) +
    disp("1h44", 300, 352, CREAM, 1.8, inT=0.08) +
    ribbon("约 1 小时 44 分 · 走南澳大桥", 150, 760, 780, rot=-1, inT=0.18, size=46) +
    f'<div data-anim="rise" data-in="0.12" data-rot="0" data-dur="0.42" style="position:absolute;left:30px;top:930px;z-index:20;width:1020px;">{bridge_scene_svg(1020)}</div>' +
    ribbon("机场 → 南澳岛 · 73.4 km", 70, 1400, 520, rot=1, inT=0.28, size=36, cls="c") +
    '<div class="moon" style="left:860px;top:180px;width:110px;height:110px;"></div><div class="stars"></div>'
)))

# 10 TOTAL 7h41 / 728
panels.append(("cream", "全程合计", (
    disp("7h41", 400, 128, RED, -2) +
    disp("¥728", 300, 552, INK, 1.5, inT=0.14) +
    paper(64, 1010, 600, 450, (
        f'<div style="background:{INK};color:{CREAM};font-size:40px;font-weight:900;padding:12px 28px 16px;">路线清单 · 全程约 ¥728</div>'
        f'<div style="padding:22px 28px 0;font-size:34px;font-weight:800;line-height:1.95;">'
        f'<div>☑ 地铁 4 号线 + 14 号线</div>'
        f'<div>☑ 东航 MU2209 直飞</div>'
        f'<div>☑ 打车 73.4 km 上岛</div>'
        f'<div style="color:{RED};font-size:44px;margin-top:8px;">总计 ¥727.9 搞定！</div></div>'
    ), rot=-1.8, inT=0.2) +
    mwrap("smug", "point", 652, 1040, w=370, phase=0.5) +
    stamp("搞定!", 590, 930, rot=7, size=84)
)))

# 11 COMBO
panels.append(("red", "一套丝滑连招", (
    disp("丝滑三连", 210, 130, CREAM, -1.6) +
    ribbon("地铁 → 飞机 → 打车，不用动脑", 150, 430, 780, rot=-1, inT=0.14, size=42) +
    paper(64, 530, 952, 196, (
        f'<div style="display:flex;align-items:center;gap:26px;padding:28px 34px;">'
        f'<div style="width:96px;height:96px;flex:none;border-radius:50%;background:{RED};border:6px solid {INK};display:flex;align-items:center;justify-content:center;color:{CREAM};font-size:52px;font-weight:900;">1</div>'
        f'<div><div style="font-size:56px;font-weight:900;line-height:1.05;">地铁 4 号线 + 14 号线</div>'
        f'<div style="font-size:30px;font-weight:700;color:rgba(24,19,15,.66);margin-top:6px;">西安北站内换乘，直达机场 T5</div></div></div>'
    ), rot=-1.5, inT=0.12) +
    paper(64, 750, 952, 196, (
        f'<div style="display:flex;align-items:center;gap:26px;padding:28px 34px;">'
        f'<div style="width:96px;height:96px;flex:none;border-radius:50%;background:{RED};border:6px solid {INK};display:flex;align-items:center;justify-content:center;color:{CREAM};font-size:52px;font-weight:900;">2</div>'
        f'<div><div style="font-size:56px;font-weight:900;line-height:1.05;">东航 MU2209 直飞</div>'
        f'<div style="font-size:30px;font-weight:700;color:rgba(24,19,15,.66);margin-top:6px;">20:00 起飞 · 22:55 落地揭阳潮汕</div></div></div>'
    ), rot=1.1, inT=0.20) +
    paper(64, 970, 952, 196, (
        f'<div style="display:flex;align-items:center;gap:26px;padding:28px 34px;">'
        f'<div style="width:96px;height:96px;flex:none;border-radius:50%;background:{RED};border:6px solid {INK};display:flex;align-items:center;justify-content:center;color:{CREAM};font-size:52px;font-weight:900;">3</div>'
        f'<div><div style="font-size:56px;font-weight:900;line-height:1.05;">打车 73.4 km 上岛</div>'
        f'<div style="font-size:30px;font-weight:700;color:rgba(24,19,15,.66);margin-top:6px;">约 1 小时 44 分，跨南澳大桥</div></div></div>'
    ), rot=-1.2, inT=0.28) +
    mwrap("happy", "cheer", 716, 1200, w=320, phase=0.7) +
    burst("稳!", 120, 1220, w=230, rot=-8, inT=0.4)
)))

# 12 EARLY FLIGHT
panels.append(("cream", "白天直飞 · 早班", (
    disp("想白天到？", 175, 126, RED, -1.8) +
    f'<div data-anim="rise" data-in="0.14" data-rot="0" style="position:absolute;left:742px;top:420px;z-index:18;">{sun_svg(240)}</div>' +
    disp("07:20", 300, 420, INK, 1.5, inT=0.1) +
    paper(64, 812, 952, 330, (
        f'<div style="display:flex;align-items:center;justify-content:space-between;background:{RED};color:{CREAM};padding:10px 30px 14px;border-bottom:6px solid {INK};">'
        f'<span style="font-size:38px;font-weight:900;">早班 · 9C6459</span><span style="font-size:30px;font-weight:800;">直飞潮汕</span></div>'
        f'<div style="display:flex;align-items:center;justify-content:center;gap:26px;padding-top:26px;">'
        f'<span style="font-size:100px;font-weight:900;letter-spacing:-.02em;">07:20</span>'
        f'<span style="font-size:64px;font-weight:900;color:{RED};">→</span>'
        f'<span style="font-size:100px;font-weight:900;letter-spacing:-.02em;">10:35</span></div>'
        f'<div style="text-align:center;font-size:30px;font-weight:700;color:rgba(24,19,15,.66);margin-top:8px;">西安咸阳 T5 → 揭阳潮汕 · 落地后打车约 1 小时 44 分上岛</div>'
    ), rot=-1.2, inT=0.18) +
    mwrap("happy", "cheer", 70, 1180, w=340, phase=0.2) +
    stamp("早班冲!", 640, 1180, rot=-7, size=84)
)))

# 13 NOON FLIGHT
panels.append(("red", "白天直飞 · 午班", (
    disp("12:45", 350, 128, CREAM, -2) +
    ribbon("午班 · 9C6473 · 一样直飞", 190, 560, 700, rot=1.2, inT=0.18, size=46) +
    paper(64, 672, 952, 360, (
        f'<div style="display:flex;align-items:center;justify-content:space-between;padding:26px 34px 0;">'
        f'<span style="font-size:46px;font-weight:900;">9C6473</span><span style="font-size:34px;font-weight:800;color:{RED};">直飞潮汕</span></div>'
        f'<div style="display:flex;align-items:center;justify-content:center;gap:24px;padding-top:22px;">'
        f'<span style="font-size:112px;font-weight:900;">12:45</span>'
        f'<span style="font-size:70px;font-weight:900;color:{RED};">→</span>'
        f'<span style="font-size:112px;font-weight:900;color:{RED};">16:00</span></div>'
        f'<div style="text-align:center;font-size:30px;font-weight:700;color:rgba(24,19,15,.66);margin-top:6px;">西安咸阳 T5 → 揭阳潮汕 · 下午到也不耽误上岛</div>'
    ), rot=1.6, inT=0.12) +
    stamp("一样香!", 610, 1064, rot=-8, size=86) +
    mwrap("smug", "point", 84, 1100, w=350, phase=0.9) +
    burst("香!", 820, 1220, w=200, rot=8, inT=0.36)
)))

# 14 HIGH-SPEED RAIL
panels.append(("black", "备选方案 · 高铁", (
    disp("高铁？", 306, 126, CREAM, 1.8) +
    disp("14h14", 330, 448, CREAM, -1.8, inT=0.08) +
    ribbon("十四个小时十四分，你确定？", 140, 838, 800, rot=-1.2, inT=0.18, size=46) +
    f'<div data-anim="slideR" data-in="0.14" data-rot="0" data-dur="0.45" style="position:absolute;left:100px;top:910px;z-index:20;width:880px;">{train_svg(880)}</div>' +
    stamp("换乘×2", 610, 1304, rot=-7, size=74) +
    ribbon("G840 + G6357 · 西安北→衡阳东→汕头", 70, 1404, 940, rot=0.6, inT=0.3, size=34, cls="c")
)))

# 15 HSR PRICE / TRANSFER
panels.append(("cream", "高铁方案 · 换乘", (
    disp("换乘到麻", 210, 126, RED, -1.6) +
    paper(64, 448, 952, 300, (
        f'<div style="padding:20px 30px 0;font-size:32px;font-weight:900;color:{RED};letter-spacing:.06em;">G840 + G6357 · 全程 14h14</div>'
        f'<div style="display:flex;align-items:center;justify-content:space-between;padding:28px 34px 0;">'
        f'<div style="text-align:center;"><div style="font-size:54px;font-weight:900;">西安北</div><div style="font-size:28px;font-weight:700;color:rgba(24,19,15,.6);">12 站</div></div>'
        f'<div style="font-size:52px;font-weight:900;color:{RED};">→</div>'
        f'<div style="text-align:center;"><div style="font-size:54px;font-weight:900;">衡阳东</div><div style="font-size:30px;font-weight:900;color:{RED};">换乘</div></div>'
        f'<div style="font-size:52px;font-weight:900;color:{RED};">→</div>'
        f'<div style="text-align:center;"><div style="font-size:54px;font-weight:900;">汕头</div><div style="font-size:28px;font-weight:700;color:rgba(24,19,15,.6);">再打车 59 分</div></div></div>'
    ), rot=-1.4, inT=0.12) +
    disp("¥1341", 330, 782, RED, 1.8, inT=0.18) +
    stamp("换乘×2", 614, 1092, rot=-8, size=86) +
    mwrap("tired", "down", 76, 1104, w=350, phase=0.5) +
    ribbon("总耗时 14h14 · 约 ¥1341", 536, 1330, 480, rot=1.5, inT=0.3, size=28, cls="c")
)))

# 16 VERDICT
panels.append(("red", "对比 · 到底选谁", (
    disp("图啥？", 310, 122, CREAM, 2.2) +
    paper(64, 500, 952, 560, (
        f'<div style="padding:26px 34px 0;">'
        f'<div class="rowline"><div class="bar-label">飞机 + 打车 <span style="color:{RED};">7h41</span></div><div style="font-size:34px;font-weight:900;">约 ¥728</div></div>'
        f'<div class="bar-track"><div class="bar-fill" style="width:44%;"></div></div>'
        f'<div style="margin-top:46px;">'
        f'<div class="rowline"><div class="bar-label">高铁 14h14</div><div style="font-size:34px;font-weight:900;">约 ¥1341</div></div>'
        f'<div class="bar-track"><div class="bar-fill dark" style="width:100%;"></div></div></div>'
        f'<div style="margin-top:44px;font-size:38px;font-weight:900;color:{RED};">时间多花一倍，还贵 600 多！</div>'
        f'<div style="margin-top:10px;font-size:30px;font-weight:700;color:rgba(24,19,15,.68);">能直飞，就别拖着箱子换乘</div>'
        f'</div>'
    ), rot=-0.8, inT=0.12) +
    mwrap("angry", "shrug", 690, 1110, w=320, phase=0.4) +
    ribbon("时间翻倍 · 还更贵", 80, 1140, 590, rot=-2, inT=0.26, size=50) +
    burst("亏!", 360, 1250, w=210, rot=-8, inT=0.4)
)))

# 17 22:55 TIP 1
panels.append(("black", "出发前 · 提醒 01", (
    disp("22:55", 330, 126, CREAM, -1.5) +
    '<div class="moon" style="left:872px;top:138px;width:104px;height:104px;"></div><div class="stars"></div>' +
    ribbon("晚班机落地 · 确实有点晚", 140, 552, 800, rot=-1.2, inT=0.18, size=48) +
    mwrap("tired", "down", 74, 700, w=430, phase=0.3) +
    paper(540, 848, 470, 250, (
        f'<div style="padding:24px 30px;font-size:44px;font-weight:900;line-height:1.3;">到家都快后半夜了<br>'
        f'<span style="font-size:32px;font-weight:700;color:{RED};">带老人小孩，真的扛不住</span></div>'
    ), rot=2.2, inT=0.22) +
    f'<div style="position:absolute;left:640px;top:1110px;z-index:24;font-size:74px;font-weight:900;color:{CREAM};letter-spacing:.08em;transform:rotate(-8deg);">Z z z</div>' +
    f'<div class="mwrap" data-anim="rise" data-in="0.26" data-rot="0" style="left:170px;top:1130px;width:180px;"><div data-bob="2.0">{suitcase_svg(180)}</div></div>'
)))

# 18 TIP 1 ADVICE
panels.append(("cream", "提醒 01 · 带娃出行", (
    disp("带娃听劝", 206, 126, RED, -1.6) +
    f'<div data-anim="rise" data-in="0.14" data-rot="0" style="position:absolute;left:774px;top:424px;z-index:18;">{sun_svg(220)}</div>' +
    paper(64, 462, 690, 280, (
        f'<div style="padding:26px 32px;font-size:58px;font-weight:900;line-height:1.2;">白天直飞，<br>'
        f'<span style="color:{RED};">落地不摸黑！</span></div>'
        f'<div style="position:absolute;left:32px;bottom:22px;font-size:30px;font-weight:700;color:rgba(24,19,15,.68);">老人小孩少折腾，上岛更从容</div>'
    ), rot=-1.8, inT=0.12) +
    f'<div class="pillrow" data-anim="pop" data-in="0.24" data-rot="0" style="left:74px;top:800px;">'
    f'<span class="pill">早班 07:20</span><span class="pill red">午班 12:45</span></div>' +
    mwrap("happy", "cheer", 560, 850, w=410, phase=0.6) +
    burst("听劝!", 120, 1110, w=260, rot=-8, inT=0.38)
)))

# 19 TIP 2 BOOK EARLY
panels.append(("red", "出发前 · 提醒 02", (
    disp("跨年！", 306, 122, CREAM, -2) +
    f'<div data-anim="pop" data-in="0.12" data-rot="-2.5" style="position:absolute;left:70px;top:486px;z-index:20;">{calendar_svg(430)}</div>' +
    mwrap("shout", "bothup", 552, 520, w=430, phase=0.2) +
    stamp("提前订!", 76, 990, rot=-6, size=92) +
    paper(64, 1112, 952, 200, (
        f'<div style="padding:26px 34px;font-size:44px;font-weight:900;line-height:1.3;">跨年出行，千万别临时抱佛脚<br>'
        f'<span style="font-size:32px;font-weight:700;color:{RED};">越临近，票、车、房越紧张</span></div>'
    ), rot=-1.2, inT=0.26)
)))

# 20 CHECKLIST
panels.append(("black", "提醒 02 · 提前锁定", (
    disp("先订票，再订房", 148, 126, CREAM, -1.6) +
    paper(64, 440, 600, 580, (
        f'<div style="background:{RED};color:{CREAM};font-size:40px;font-weight:900;text-align:center;padding:12px 0 16px;letter-spacing:.06em;">跨年出行清单</div>'
        + "".join(
            f'<div style="display:flex;align-items:center;gap:22px;padding:30px 34px 0;font-size:60px;font-weight:900;">'
            f'<span style="display:inline-flex;width:74px;height:74px;border:6px solid {INK};background:{CREAM};align-items:center;justify-content:center;color:{RED};font-size:56px;flex:none;">✓</span>{t}</div>'
            for t in ("机票", "包车", "住宿")
        ) +
        f'<div style="position:absolute;left:34px;bottom:22px;font-size:28px;font-weight:700;color:rgba(24,19,15,.64);">先订机票，再订房，最后约车</div>'
    ), rot=-1.6, inT=0.12) +
    mwrap("smug", "point", 690, 640, w=330, phase=0.8) +
    f'<div data-anim="rise" data-in="0.24" data-rot="0" style="position:absolute;left:700px;top:1080px;z-index:23;width:200px;" data-bob="1.0">{phone_svg(200)}</div>' +
    stamp("提前订!", 96, 1048, rot=-7, size=78)
)))

# 21 COLLECT
panels.append(("cream", "收藏这条路线", (
    disp("收藏这条！", 196, 124, RED, -1.6) +
    f'<div data-anim="pop" data-in="0.12" data-rot="-2" style="position:absolute;left:356px;top:452px;z-index:22;width:360px;">{bookmark_svg(360)}</div>' +
    paper(64, 920, 952, 260, (
        f'<div style="padding:24px 34px;font-size:52px;font-weight:900;line-height:1.25;">西安 → 南澳岛 · 最方便路线<br>'
        f'<span style="font-size:34px;font-weight:700;color:{RED};">地铁 4/14 号线 → MU2209 → 打车 1h44</span></div>'
    ), rot=1.4, inT=0.2) +
    mwrap("smug", "point", 64, 1134, w=340, phase=0.6) +
    burst("别抓瞎!", 670, 1190, w=290, rot=-8, inT=0.38)
)))

# 22 RECAP 3 CARDS
panels.append(("red", "照着走就行", (
    disp("照着走就行", 184, 126, CREAM, -1.5) +
    ribbon("一日速通 · 三步到位", 300, 432, 480, rot=-1, inT=0.14, size=44) +
    paper(64, 530, 294, 430, (
        f'<div style="text-align:center;padding-top:26px;"><div style="font-size:88px;font-weight:900;color:{RED};">01</div>'
        f'<div style="font-size:56px;font-weight:900;margin-top:6px;">地铁</div>'
        f'<div style="font-size:34px;font-weight:800;margin-top:10px;">4 号线<br>转 14 号线</div>'
        f'<div style="font-size:28px;font-weight:700;color:rgba(24,19,15,.62);margin-top:14px;">到机场 T5</div></div>'
    ), rot=-2, inT=0.12) +
    paper(393, 530, 294, 430, (
        f'<div style="text-align:center;padding-top:26px;"><div style="font-size:88px;font-weight:900;color:{RED};">02</div>'
        f'<div style="font-size:56px;font-weight:900;margin-top:6px;">飞机</div>'
        f'<div style="font-size:34px;font-weight:800;margin-top:10px;">MU2209<br>直飞 2h55</div>'
        f'<div style="font-size:28px;font-weight:700;color:rgba(24,19,15,.62);margin-top:14px;">约 ¥500</div></div>'
    ), rot=1.6, inT=0.2) +
    paper(722, 530, 294, 430, (
        f'<div style="text-align:center;padding-top:26px;"><div style="font-size:88px;font-weight:900;color:{RED};">03</div>'
        f'<div style="font-size:56px;font-weight:900;margin-top:6px;">打车</div>'
        f'<div style="font-size:34px;font-weight:800;margin-top:10px;">73.4 km<br>约 1h44</div>'
        f'<div style="font-size:28px;font-weight:700;color:rgba(24,19,15,.62);margin-top:14px;">走南澳大桥</div></div>'
    ), rot=-1.8, inT=0.28) +
    ribbon("全程约 7h41 · 约 ¥728", 120, 1004, 840, rot=1, inT=0.32, size=64) +
    mwrap("happy", "cheer", 360, 1130, w=360, phase=0.4)
)))

# 23 SUNSET END
panels.append(("black", "西安 → 南澳岛", (
    disp("西安 → 南澳岛", 148, 126, CREAM, -1.4) +
    f'<div data-anim="rise" data-in="0.1" data-rot="0" data-dur="0.45" style="position:absolute;left:40px;top:380px;z-index:19;width:1000px;">{island_scene_svg(1000)}</div>' +
    ribbon("最方便，就这样走", 220, 1000, 640, rot=-1.5, inT=0.26, size=60) +
    mwrap("smug", "point", 62, 1120, w=310, phase=0.6) +
    burst("就它了!", 730, 1130, w=270, rot=8, inT=0.4)
)))

# 24 CTA
panels.append(("red", "END · 收藏出发", (
    disp("收藏！", 320, 112, CREAM, -2) +
    f'<div data-pulse="1" data-rot="-3" style="position:absolute;left:366px;top:500px;z-index:24;width:360px;transform-origin:50% 40%;">{bookmark_svg(360)}</div>' +
    ribbon("出发直接用", 230, 970, 620, rot=-1.2, inT=0.2, size=76) +
    mwrap("happy", "cheer", 64, 1090, w=350, phase=0.2) +
    burst("冲!", 746, 1170, w=240, rot=9, inT=0.34) +
    f'<div style="position:absolute;left:420px;top:1110px;z-index:26;font-size:38px;font-weight:900;color:{CREAM};letter-spacing:.08em;transform:rotate(3deg);">西安 → 南澳岛</div>'
)))
