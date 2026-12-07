from lib import *

CSS = """
@page { size: A4; margin: 13mm 12mm 15mm 12mm; }
* { box-sizing: border-box; }
body { font-family: "Segoe UI", "Microsoft YaHei", Arial, sans-serif; font-size: 10pt; line-height: 1.42; color: #1d1d1f; margin: 0; }
h1 { font-size: 21pt; margin: 0 0 2px; color: #12355b; }
h2 { font-size: 14.5pt; color: #fff; background: #12355b; padding: 5px 10px; margin: 0 0 8px; border-radius: 4px; }
h3 { font-size: 11.8pt; color: #12355b; border-bottom: 2px solid #c9d6e8; padding-bottom: 2px; margin: 13px 0 5px; page-break-after: avoid; }
h4 { font-size: 10.6pt; margin: 8px 0 3px; color: #2b4a6f; page-break-after: avoid; }
.h-cn { font-weight: 600; opacity: .92; font-size: .92em; }
h3 .h-cn { color: #8a3b12; }
p { margin: 2px 0; }
.bi { margin: 4px 0; }
.en { color: #1d1d1f; }
.cn { color: #8a3b12; }
p.cn { margin-top: 1px; }
ul, ol { margin: 3px 0; padding-left: 20px; }
li { margin: 2px 0; }
ul.bil li, ol.bil li { margin: 3px 0; page-break-inside: avoid; }
.page { page-break-before: always; }
.sub { color: #555; font-size: 10.5pt; }
.box { border: 1.5px solid #c9d6e8; background: #f4f8fd; border-radius: 6px; padding: 6px 10px; margin: 6px 0; page-break-inside: avoid; }
.warn { border-color: #e8b04a; background: #fff8e8; }
.key { border-color: #3d8b5a; background: #eef8f1; }
table { border-collapse: collapse; width: 100%; margin: 5px 0; page-break-inside: avoid; font-size: 9.2pt; }
th, td { border: 1px solid #b7c4d6; padding: 3px 5px; vertical-align: top; text-align: left; }
th { background: #e3ebf5; }
.figrow { display: flex; gap: 8px; justify-content: center; page-break-inside: avoid; margin: 4px 0; }
.fig { flex: 1; max-width: 340px; text-align: center; }
.fig svg { width: 100%; height: auto; }
.cap { font-size: 8.6pt; color: #444; line-height: 1.3; }
.chain { font-size: 9.3pt; background: #fff; border: 1px dashed #9fb3cc; padding: 4px 8px; margin: 4px 0; border-radius: 4px; page-break-inside: avoid; }
.chain div:first-child { font-family: Consolas, "Microsoft YaHei", monospace; }
.small { font-size: 8.8pt; color: #555; }
.tag { display: inline-block; font-size: 8pt; padding: 0 6px; border-radius: 8px; margin-left: 4px; font-weight: 600; vertical-align: middle; }
.tag.my { background: #fde8d8; color: #8a3b12; }
.tag.ak { background: #dff1e5; color: #1b6e3a; }
.q { margin: 8px 0 4px; padding: 5px 8px; border-left: 3px solid #c9d6e8; page-break-inside: avoid; }
.q .stem { font-weight: 600; }
.q .stem-cn { color: #8a3b12; font-size: 9.4pt; margin-bottom: 2px; }
.q ol.opts { list-style: upper-alpha; margin: 2px 0; padding-left: 22px; }
.q ol.opts li { margin: 0; }
.q ol.opts .cn { font-size: 8.9pt; }
.q .ansline { margin-top: 3px; }
.ans { color: #1b6e3a; font-weight: 700; }
.exp { font-size: 9.2pt; margin-top: 2px; }
.exp .cn { display: block; }
svg text { font-family: "Segoe UI", Arial, sans-serif; }
"""

COVER = f"""
<h1>AP Macroeconomics · Unit 5 Test &amp; Group Quest Review</h1>
<h1 style="font-size:16pt;color:#8a3b12">AP 宏观经济学 · 第 5 单元测验与小组 Quest 复习（中英对照）</h1>
<div class="sub">The Long Road Ahead: How to Promote Economic Growth — Phillips Curve · Balance of Payments · Foreign Exchange · Monetary Neutrality · 2008 Crisis · plus an AD-AS / policy review</div>
<p class="small">Sources 资料来源：all 23 files linked on the JF Unit 5 Study Guide page（Study Guide 页面上链接的全部 23 份课件、笔记、练习与答案卷）. Compiled 整理于 2026-12-07.</p>
{BOX('<h4 style="margin-top:2px">Quest Info 考试信息</h4>' + BL([
 ("<b>Cumulative Quiz on Unit 5 (QUEST)</b> — week of Dec 7–11.", "第 5 单元累积测验（Quest）——12 月 7–11 日那一周。"),
 ("<b>Group Quest: 10 MCQ + 1 FRQ, worth 10 points</b> (Study Guide). The 2008 slide deck instead says “Quest on Monday – 20 MCQ” — follow what your teacher says in class.",
  "<b>小组 Quest：10 道选择题 + 1 道简答题，共 10 分</b>（Study Guide 的写法）。2008 讨论课的幻灯片写的是 “周一 Quest，20 道选择题”，两处不一致，以老师课堂说明为准。"),
 ("Teacher's prep material: <b>Prep for Quest</b> (fully solved in Part 7) + Additional FRQ practice.", "老师给的备考材料：<b>Prep for Quest 复习卷</b>（第 7 部分逐题详解）+ 额外 FRQ 练习。"),
 ("Quest Prep title: <b>Unit 5: Phillips Curve – Balance of Payments – ForEx</b>. Lesson 5.4 Bigger Connections is also in the unit.", "Quest Prep 标题范围：<b>菲利普斯曲线 – 国际收支 – 外汇市场</b>；5.4 Bigger Connections 也属于本单元。"),
 ("Course map: AP Unit 5 (20–30%) and Unit 6 (10–13%). Winter Final Dec 14–18: Part 1 = 60 MCQ, Part 2 = 3 FRQ, no reassessment.", "对应 AP 考纲 Unit 5（20–30%）和 Unit 6（10–13%）。期末考 12 月 14–18 日：第一部分 60 道选择，第二部分 3 道 FRQ，不能重考。"),
]), "key")}
<h3>Contents 目录</h3>
<ol>
<li><b>AD-AS &amp; Policy Review</b> — AD-AS 模型与财政/货币政策复习（Unit 5 的基础）</li>
<li>Phillips Curve 菲利普斯曲线（5.1）</li>
<li>Balance of Payments 国际收支（4.2 / 5.2）</li>
<li>Foreign Exchange Market 外汇市场（4.3 / 5.3）</li>
<li>Monetary Neutrality &amp; Bigger Connections 货币中性与连锁反应（5.4）</li>
<li>2008 Financial Crisis 2008 金融危机</li>
<li><b>Quest Prep — fully solved</b> 复习卷逐题详解（最重要）</li>
<li>Class White-Board Checks 课堂白板题</li>
<li>Practice Sets with Answers 各份练习题与答案（每个选项都有解释）</li>
<li>FRQs with Model Answers 简答题与参考答案</li>
<li>Cheat Sheet, Common Mistakes &amp; File List 速记表、易错点与文件清单</li>
</ol>
{BOX('<h4 style="margin-top:2px">Learning Targets 学习目标</h4>' + BL([
 ("Graph SRPC and LRPC; explain a <b>movement</b> vs. a <b>shift</b>; connect it to AD-SRAS-LRAS.", "会画短期和长期菲利普斯曲线；能区分“沿曲线移动”和“曲线平移”；能和 AD-SRAS-LRAS 图联系起来。"),
 ("Define the balance of payments, current account, capital &amp; financial account; place a transaction in the right account and say if it is a credit or debit.", "会定义国际收支、经常账户、资本与金融账户；能判断一笔交易属于哪个账户，记为贷方还是借方。"),
 ("Define appreciation and depreciation; graph the FX market; explain its shift factors; explain how changes affect a nation's economy.", "会定义升值和贬值；会画外汇市场图；能解释移动因素；能说明汇率变化如何影响一国经济。"),
 ("Explain monetary neutrality and the long-run effects of policy; connect a topic to a bigger issue using evidence (2008).", "能解释货币中性与政策的长期效果；能用证据把经济学知识和现实问题联系起来（2008 危机讨论）。"),
]))}
{BOX('<h4 style="margin-top:2px">Essential Vocab 核心词汇</h4>' + TABLE(["English", "中文", "English", "中文"], [
 ["Balance of payments", "国际收支", "Current account", "经常账户"],
 ["Financial account", "金融账户", "Trade balance / merchandise trade balance", "贸易差额 / 商品贸易差额"],
 ["Appreciate / Depreciate", "升值 / 贬值", "Equilibrium exchange rate", "均衡汇率"],
 ["Real exchange rate", "实际汇率", "Purchasing power parity (PPP)", "购买力平价"],
 ["Fixed / Floating exchange rate", "固定 / 浮动汇率", "Devaluation / Revaluation", "（官方）贬值 / 升值"],
 ["Protectionism", "贸易保护主义", "Tariff / Import quota", "关税 / 进口配额"],
 ["Phillips curve", "菲利普斯曲线", "NAIRU", "非加速通胀失业率"],
 ["Monetary neutrality", "货币中性", "Taylor rule", "泰勒规则"],
 ["Velocity of money (p.328)", "货币流通速度", "GDP deflator (p.144)", "GDP 平减指数"],
]))}
"""

# ======================== 0. AD-AS REVIEW ========================
S0 = f"""
<div class="page">
{H2("AD-AS &amp; Policy Review", "AD-AS 模型与政策复习", "1 ·")}
{B("Every Unit 5 question is built on the AD-AS model. The Phillips curve is just the AD-AS graph redrawn with unemployment and inflation, and the FX market feeds back into AD through net exports. Review this first.",
   "第 5 单元的每一道题都建立在 AD-AS 模型上：菲利普斯曲线就是把 AD-AS 图换成“失业率–通胀率”重新画；外汇市场通过净出口（NX）再影响 AD。所以先把 AD-AS 复习扎实。")}

{H3("1.1 The Axes and the Three Curves", "坐标轴和三条曲线")}
{BL([
 ("<b>Vertical axis: Price Level (PL)</b>; <b>horizontal axis: Real GDP (real output, Y)</b>.", "<b>纵轴：价格水平 PL</b>；<b>横轴：实际 GDP（实际产出 Y）</b>。"),
 ("<b>AD (aggregate demand)</b> = C + I + G + (X − M): total spending on a nation's final goods at each price level. Downward sloping.", "<b>AD（总需求）</b>= C + I + G + (X − M)：在每个价格水平下，对本国最终产品的总支出。向下倾斜。"),
 ("<b>SRAS (short-run aggregate supply)</b>: upward sloping, because in the short run nominal wages and other input prices are “sticky” — when PL rises, firms' profits rise and they produce more.", "<b>SRAS（短期总供给）</b>：向上倾斜，因为短期内名义工资等投入品价格是“粘性”的——价格水平上升时企业利润增加，于是多生产。"),
 ("<b>LRAS (long-run aggregate supply)</b>: vertical at <b>full-employment output YF</b> (potential output), where unemployment = the natural rate (NRU). In the long run input prices fully adjust, so PL does not affect output.", "<b>LRAS（长期总供给）</b>：在<b>充分就业产出 YF</b>（潜在产出）处垂直，此时失业率 = 自然失业率 NRU。长期中投入品价格完全调整，所以价格水平不影响产出。"),
])}
{FIG([(g_lr_eq(), "Long-run equilibrium: AD, SRAS and LRAS cross at one point; Y = YF.", "长期均衡：AD、SRAS、LRAS 交于一点，Y = YF。")])}

{H3("1.2 Why AD Slopes Down", "AD 为什么向下倾斜")}
{BL([
 ("<b>Real-wealth (real-balances) effect</b>: lower PL → money buys more → people feel richer → C↑.", "<b>实际财富效应</b>：价格水平↓ → 手里的钱更值钱 → 人们觉得更富有 → 消费 C↑。"),
 ("<b>Interest-rate effect</b>: lower PL → people need less money for purchases → interest rates fall → I↑ and C↑.", "<b>利率效应</b>：价格水平↓ → 交易所需货币减少 → 利率↓ → 投资 I↑、消费↑。"),
 ("<b>Exchange-rate (foreign-purchases) effect</b>: lower PL → domestic goods cheaper than foreign goods → X↑, M↓ → NX↑.", "<b>汇率/外国购买效应</b>：价格水平↓ → 本国商品比外国商品便宜 → 出口↑、进口↓ → 净出口↑。"),
 ("A change in PL causes a <b>movement along</b> AD; only a change in C, I, G or NX <b>shifts</b> AD.", "价格水平变化只会造成<b>沿 AD 曲线移动</b>；只有 C、I、G、NX 本身变化才会让 AD <b>平移</b>。"),
])}

{H3("1.3 What Shifts AD", "AD 的移动因素")}
{TABLE(["Component 组成", "AD increases (shifts right) 右移", "AD decreases (shifts left) 左移"], [
 ["C — Consumption 消费", "Wealth↑, consumer confidence↑, personal income taxes↓, household debt↓<br><span class='cn'>财富↑、消费者信心↑、个人所得税↓、家庭债务↓</span>", "Wealth↓ (stock/house prices fall), confidence↓, taxes↑<br><span class='cn'>财富↓（股价房价下跌）、信心↓、税↑</span>"],
 ["I — Investment 投资", "Interest rates↓, business confidence↑, new technology, business taxes↓<br><span class='cn'>利率↓、企业信心↑、新技术、企业税↓</span>", "Interest rates↑, pessimism, excess capacity<br><span class='cn'>利率↑、悲观、产能过剩</span>"],
 ["G — Government spending 政府支出", "G↑ (expansionary fiscal policy)<br><span class='cn'>政府支出↑（扩张性财政政策）</span>", "G↓ (contractionary fiscal policy)<br><span class='cn'>政府支出↓（紧缩性财政政策）</span>"],
 ["NX — Net exports 净出口", "Foreign incomes↑, domestic currency depreciates, foreign tastes for our goods↑<br><span class='cn'>外国收入↑、本币贬值、外国更喜欢本国商品</span>", "Domestic currency appreciates, foreign recession<br><span class='cn'>本币升值、外国衰退</span>"],
])}
{BOX(B("<b>Teacher's mnemonic P.E.W.S</b> — <b>P</b>olicy (fiscal = government, monetary = central bank) · <b>E</b>xpectations about the health of the economy · <b>W</b>ealth · <b>S</b>ize of stock (stock-market wealth).",
       "<b>老师的口诀 P.E.W.S</b>——<b>P</b> 政策（财政 = 政府；货币 = 央行）· <b>E</b> 对经济前景的预期 · <b>W</b> 财富 · <b>S</b> 股市规模（股市财富）。"))}

{H3("1.4 What Shifts SRAS and LRAS", "SRAS 与 LRAS 的移动因素")}
{TABLE(["Curve 曲线", "Shifters 移动因素", "Example 例子"], [
 ["SRAS", "<b>T.I.E</b>: Technology / productivity; Input prices (nominal wages, oil, raw materials); Expectations of inflation. Also supply shocks, business taxes, subsidies, regulation.<br><span class='cn'><b>T.I.E</b>：技术/生产率；投入品价格（名义工资、石油、原材料）；通胀预期。另有供给冲击、企业税、补贴、监管。</span>",
  "Oil price↑ → SRAS shifts left. Productivity↑ → SRAS shifts right. Workers expect higher inflation → demand higher wages → SRAS shifts left.<br><span class='cn'>油价↑ → SRAS 左移；生产率↑ → SRAS 右移；工人预期通胀↑ → 要求更高工资 → SRAS 左移。</span>"],
 ["LRAS", "Quantity or quality of resources (labor force, physical capital, human capital/education), technology, institutions.<br><span class='cn'>资源的数量或质量（劳动力、物质资本、人力资本/教育）、技术、制度。</span>",
  "Better education, more capital, new technology → LRAS right = <b>economic growth</b> (PPC shifts out).<br><span class='cn'>教育提高、资本增加、技术进步 → LRAS 右移 = <b>经济增长</b>（生产可能性曲线外移）。</span>"],
])}
{FIG([(g_supply_shock(), "Negative supply shock: SRAS shifts left → PL↑ and Y↓ = stagflation.", "负向供给冲击：SRAS 左移 → 价格↑、产出↓ = 滞胀。"),
      (g_lras_shift(), "Economic growth: LRAS shifts right (YF1 → YF2).", "经济增长：LRAS 右移（YF1 → YF2）。")])}

{H3("1.5 Output Gaps", "产出缺口")}
{TABLE(["", "Recessionary gap 衰退缺口", "Inflationary gap 通胀缺口"], [
 ["Where 位置", "Equilibrium <b>left</b> of LRAS: Y &lt; YF<br><span class='cn'>均衡点在 LRAS <b>左侧</b>：Y &lt; YF</span>", "Equilibrium <b>right</b> of LRAS: Y &gt; YF<br><span class='cn'>均衡点在 LRAS <b>右侧</b>：Y &gt; YF</span>"],
 ["Unemployment 失业", "U &gt; NRU (cyclical unemployment &gt; 0)<br><span class='cn'>失业率高于自然失业率（存在周期性失业）</span>", "U &lt; NRU<br><span class='cn'>失业率低于自然失业率</span>"],
 ["Main worry 主要担心", "Cyclical unemployment<br><span class='cn'>周期性失业</span>", "Inflationary pressure<br><span class='cn'>通胀压力</span>"],
 ["Fix 应对政策", "Expansionary fiscal/monetary policy<br><span class='cn'>扩张性财政/货币政策</span>", "Contractionary fiscal/monetary policy<br><span class='cn'>紧缩性财政/货币政策</span>"],
 ["Phillips curve 菲利普斯曲线", "Point to the <b>right</b> of LRPC on SRPC<br><span class='cn'>SRPC 上 LRPC <b>右边</b>的点</span>", "Point to the <b>left</b> of LRPC on SRPC<br><span class='cn'>SRPC 上 LRPC <b>左边</b>的点</span>"],
])}
{FIG([(g_recession(), "Recessionary gap (Y1 &lt; YF).", "衰退缺口（Y1 &lt; YF）。"), (g_inflation(), "Inflationary gap (Y1 &gt; YF).", "通胀缺口（Y1 &gt; YF）。")])}

{H3("1.6 Long-Run Self-Adjustment", "长期自我调整")}
{B("If the government does nothing, the economy returns to YF on its own because nominal wages eventually adjust. <b>Recessionary gap</b>: high unemployment → nominal wages fall → SRAS shifts right → Y back to YF, PL lower. <b>Inflationary gap</b>: labor shortage → nominal wages rise → SRAS shifts left → Y back to YF, PL higher.",
   "即使政府不干预，经济最终也会自己回到 YF，因为名义工资会调整。<b>衰退缺口</b>：失业高 → 名义工资下降 → SRAS 右移 → 产出回到 YF，价格水平更低。<b>通胀缺口</b>：劳动力短缺 → 名义工资上升 → SRAS 左移 → 产出回到 YF，价格水平更高。")}
{FIG([(g_selfadj_rec(), "Recessionary gap closes: SRAS1 → SRAS2 (right).", "衰退缺口自动消除：SRAS 右移。"),
      (g_selfadj_inf(), "Inflationary gap closes: SRAS1 → SRAS2 (left).", "通胀缺口自动消除：SRAS 左移。")])}
{B("This is exactly why the <b>Phillips curve</b> shifts in the long run: the SRAS shift on this graph is the SRPC shift on the Phillips-curve graph (Part 2).",
   "这正是<b>菲利普斯曲线</b>长期会移动的原因：这张图上 SRAS 的平移，就对应菲利普斯曲线图上 SRPC 的平移（见第 2 部分）。")}
</div>

<div class="page">
{H3("1.7 Fiscal Policy and the Multiplier", "财政政策与乘数")}
{TABLE(["", "Expansionary 扩张性", "Contractionary 紧缩性"], [
 ["Used for 用于", "Recessionary gap 衰退缺口", "Inflationary gap 通胀缺口"],
 ["Tools 工具", "G↑, taxes↓, transfers↑<br><span class='cn'>增加政府支出、减税、增加转移支付</span>", "G↓, taxes↑, transfers↓<br><span class='cn'>减少政府支出、加税、减少转移支付</span>"],
 ["Effect 效果", "AD shifts right → PL↑, Y↑, U↓<br><span class='cn'>AD 右移 → 价格↑、产出↑、失业↓</span>", "AD shifts left → PL↓, Y↓, U↑<br><span class='cn'>AD 左移 → 价格↓、产出↓、失业↑</span>"],
 ["Budget 预算", "Moves toward deficit<br><span class='cn'>趋向赤字</span>", "Moves toward surplus<br><span class='cn'>趋向盈余</span>"],
])}
{BL([
 ("<b>Spending multiplier</b> = 1 / MPS = 1 / (1 − MPC). Max change in real GDP = multiplier × ΔG.", "<b>支出乘数</b> = 1 / MPS = 1 / (1 − MPC)。实际 GDP 的最大变化 = 乘数 × 政府支出变化。"),
 ("<b>Tax multiplier</b> = −MPC / MPS (always one smaller in size than the spending multiplier).", "<b>税收乘数</b> = −MPC / MPS（绝对值比支出乘数小 1）。"),
 ("Example (4.4 FRQ): MPC = 0.8 → multiplier = 1/0.2 = 5 → ΔG = $100B gives a maximum ΔY of <b>$500B</b>.", "例（4.4 FRQ）：MPC = 0.8 → 乘数 = 1/0.2 = 5 → 政府支出增加 1000 亿美元，实际产出最多增加 <b>5000 亿美元</b>。"),
 ("<b>Crowding out</b>: a government deficit means more borrowing → demand for loanable funds↑ → real interest rate↑ → private investment↓. The higher interest rate also attracts foreign capital → the currency <b>appreciates</b> (used in ForEx MCQ #5).", "<b>挤出效应</b>：财政赤字意味着政府借更多钱 → 可贷资金需求↑ → 实际利率↑ → 私人投资↓。更高的利率还会吸引外国资本 → 本币<b>升值</b>（ForEx MCQ 第 5 题就考这个）。"),
])}
{FIG([(g_loanable(), "Loanable funds: government borrowing shifts D right → real interest rate r1 → r2.", "可贷资金市场：政府借款使需求右移 → 实际利率上升。"),
      (g_expansion_fix(), "Expansionary policy closes a recessionary gap: AD1 → AD2.", "扩张性政策消除衰退缺口：AD 右移。")])}

{H3("1.8 Monetary Policy — Limited Reserves", "货币政策：有限准备金体系")}
{B("In a <b>limited-reserves</b> system the money supply (MS) is vertical and set by the central bank; money demand (MD) slopes down. The equilibrium is the <b>nominal interest rate</b>.",
   "在<b>有限准备金</b>体系下，货币供给 MS 由央行决定，是一条垂直线；货币需求 MD 向下倾斜。两者交点决定<b>名义利率</b>。")}
{TABLE(["Tool 工具", "Expansionary (MS↑) 扩张", "Contractionary (MS↓) 紧缩"], [
 ["Open-market operations 公开市场操作", "<b>Buy</b> government bonds<br><span class='cn'>央行<b>买入</b>政府债券</span>", "<b>Sell</b> government bonds<br><span class='cn'>央行<b>卖出</b>政府债券</span>"],
 ["Discount rate 贴现率", "Lower 降低", "Raise 提高"],
 ["Reserve requirement 法定准备金率", "Lower 降低", "Raise 提高"],
])}
{FIG([(g_money_limited(), "Buying bonds: MS1 → MS2, nominal interest rate falls (i1 → i2).", "买债券：货币供给右移，名义利率下降。"),
      (g_money_md(), "Real GDP or PL rises → MD shifts right → interest rate rises.", "实际 GDP 或价格水平上升 → 货币需求右移 → 利率上升。")])}
{CH("Expansionary: buy bonds → MS↑ → i↓ → I↑ (and interest-sensitive C↑) → AD↑ → PL↑, real GDP↑, U↓",
    "扩张性：买债券 → 货币供给↑ → 利率↓ → 投资↑（及对利率敏感的消费↑）→ AD↑ → 价格↑、实际产出↑、失业↓")}
{CH("Contractionary: sell bonds → MS↓ → i↑ → I↓ → AD↓ → PL↓, real GDP↓, U↑",
    "紧缩性：卖债券 → 货币供给↓ → 利率↑ → 投资↓ → AD↓ → 价格↓、实际产出↓、失业↑")}

{H3("1.9 Monetary Policy — Ample Reserves", "货币政策：充足准备金体系")}
{B("The Fed today has <b>ample reserves</b>: the supply of reserves is on the flat part of the demand curve, so small open-market operations do not move rates. Instead the Fed sets <b>administered rates</b> — mainly the <b>interest on reserve balances (IORB)</b> — and the policy rate follows.",
   "现在美联储处于<b>充足准备金</b>体系：准备金供给落在需求曲线的平坦部分，小规模公开市场操作改变不了利率。所以美联储直接设定<b>管理利率（administered rates）</b>——主要是<b>准备金余额利率 IORB</b>——政策利率随之变化。")}
{FIG([(g_ample(), "Lowering IORB shifts the flat part of reserve demand down → policy rate falls.", "降低 IORB → 准备金需求的平坦部分下移 → 政策利率下降。")])}
{BOX(B("<b>Exam rule</b>: “limited reserves” → answer with open-market operations / discount rate / reserve requirement. “Ample reserves” → answer with <b>changing administered interest rates (e.g., IORB)</b>. Lower the rate = expansionary; raise it = contractionary.",
       "<b>考试规则</b>：题目说 “limited reserves” → 答公开市场操作 / 贴现率 / 准备金率；说 “ample reserves” → 答<b>调整管理利率（如 IORB）</b>。降低利率 = 扩张，提高利率 = 紧缩。"), "warn")}

{H3("1.10 How Unit 5 Connects Back to AD-AS", "第 5 单元如何连回 AD-AS")}
{TABLE(["AD-AS graph AD-AS 图", "Phillips curve 菲利普斯曲线", "FX / BOP 外汇 / 国际收支"], [
 ["AD shifts 移动", "Movement <b>along</b> SRPC<br><span class='cn'>沿 SRPC 移动</span>", "Interest rates change → capital flows → currency value<br><span class='cn'>利率变化 → 资本流动 → 汇率变化</span>"],
 ["SRAS shifts 移动", "SRPC <b>shifts</b> the opposite way<br><span class='cn'>SRPC 反方向平移</span>", "—"],
 ["LRAS shifts 移动", "LRPC shifts (NRU changes)<br><span class='cn'>LRPC 平移（自然失业率变化）</span>", "—"],
 ["NX changes 净出口变化", "Movement along SRPC<br><span class='cn'>沿 SRPC 移动</span>", "Currency depreciates → NX↑ → AD↑; appreciates → NX↓ → AD↓<br><span class='cn'>本币贬值 → NX↑ → AD↑；升值 → NX↓ → AD↓</span>"],
])}
</div>
"""

# ======================== 1. PHILLIPS CURVE ========================
S1 = f"""
<div class="page">
{H2("Phillips Curve (Lesson 5.1)", "菲利普斯曲线", "2 ·")}
{B("<b>EQ:</b> How do changes in one area of the economy ripple across the entire economy? <b>LT:</b> I can graph the Phillips curve in the short run and the long run, and shift it based on shifts in the main macro graph (AD-SRAS).",
   "<b>核心问题：</b>经济中一个领域的变化如何波及整个经济？<b>学习目标：</b>会画短期和长期菲利普斯曲线，并能根据主宏观图（AD-SRAS）的变化移动它。")}

{H3("2.1 Definitions", "定义")}
{BL([
 ("<b>Axes</b>: vertical = <b>inflation rate (%)</b>; horizontal = <b>unemployment rate (%)</b>.", "<b>坐标轴</b>：纵轴 = <b>通胀率（%）</b>；横轴 = <b>失业率（%）</b>。"),
 ("<b>SRPC</b> (short-run Phillips curve): the <b>negative short-run relationship</b> between unemployment and inflation — downward sloping. Lower unemployment comes with higher inflation: a trade-off.", "<b>SRPC 短期菲利普斯曲线</b>：失业率与通胀率之间<b>短期的负相关关系</b>——向下倾斜。失业更低就伴随通胀更高，二者存在取舍（trade-off）。"),
 ("<b>LRPC</b> (long-run Phillips curve): the relationship after expectations of inflation have fully adjusted — <b>vertical at the natural rate of unemployment</b>. No long-run trade-off.", "<b>LRPC 长期菲利普斯曲线</b>：通胀预期完全调整之后的关系——<b>在自然失业率处垂直</b>。长期没有取舍关系。"),
 ("<b>NRU</b> (natural rate of unemployment) = frictional + structural unemployment. Also called <b>NAIRU</b>, the non-accelerating-inflation rate of unemployment.", "<b>NRU 自然失业率</b> = 摩擦性失业 + 结构性失业，也叫 <b>NAIRU</b>（不会使通胀加速的失业率）。"),
 ("<b>Cyclical unemployment</b> shows up as the distance between the economy's point on SRPC and the LRPC.", "<b>周期性失业</b>体现为经济在 SRPC 上的位置与 LRPC 之间的距离。"),
 ("The Fed's <b>dual mandate</b>: low unemployment (maximum employment) and low, stable inflation (target ≈ 2%). The Phillips curve shows why these goals can conflict in the short run.", "美联储的<b>双重使命</b>：低失业（最大就业）和低而稳定的通胀（目标约 2%）。菲利普斯曲线说明了为什么这两个目标在短期会冲突。"),
])}
{FIG([(g_pc_basic(), "A = long-run equilibrium (U = NRU). AD↑ → move to B; AD↓ → move to C.", "A 点 = 长期均衡（失业 = NRU）。AD↑ → 移到 B；AD↓ → 移到 C。")])}

{H3("2.2 Movement Along SRPC = AD Changes", "沿 SRPC 移动 = AD 变化")}
{TABLE(["AD change AD 变化", "AD-AS graph AD-AS 图", "Phillips curve 菲利普斯曲线", "Examples 例子"], [
 ["<b>AD↑</b> positive demand shock<br><span class='cn'>正向需求冲击</span>", "PL↑, real GDP↑<br><span class='cn'>价格↑、产出↑</span>", "Move <b>up/left</b> along SRPC: inflation↑, unemployment↓ (below NRU)<br><span class='cn'>沿 SRPC <b>向左上</b>：通胀↑、失业↓（低于 NRU）</span>", "G↑, taxes↓, NX↑, wealth↑, buy bonds / lower rates<br><span class='cn'>政府支出↑、减税、净出口↑、财富↑、买债券/降息</span>"],
 ["<b>AD↓</b> negative demand shock<br><span class='cn'>负向需求冲击</span>", "PL↓, real GDP↓ (recessionary gap)<br><span class='cn'>价格↓、产出↓（衰退缺口）</span>", "Move <b>down/right</b> along SRPC: inflation↓, unemployment↑ (more cyclical unemployment)<br><span class='cn'>沿 SRPC <b>向右下</b>：通胀↓、失业↑（周期性失业增加）</span>", "G↓, taxes↑, wealth↓, falling confidence (U.S. economy, April 2020)<br><span class='cn'>政府支出↓、加税、财富↓、信心下降（2020 年 4 月的美国）</span>"],
])}
{FIG([(g_ad_shift_right(), "AD-AS: AD shifts right, E1 → E2 (PL↑, Y↑).", "AD-AS 图：AD 右移，E1 → E2（价格↑、产出↑）。"),
      (g_pc_basic(), "Same event on the Phillips curve: A → B.", "同一事件在菲利普斯曲线上：A → B。")])}
{B("<b>Why does this happen?</b> When AD rises, firms sell more and hire more workers, so unemployment falls. At the same time stronger spending pushes prices up, so inflation rises. That is the short-run trade-off.",
   "<b>为什么？</b>AD 上升时，企业卖得更多、雇更多工人，所以失业下降；同时更强的支出推高价格，所以通胀上升。这就是短期的取舍关系。")}

{H3("2.3 Shift of SRPC = SRAS Changes (“Phillip It”)", "SRPC 平移 = SRAS 变化")}
{BL([
 ("<b>Rule: SRPC moves the opposite way from SRAS.</b>", "<b>规则：SRPC 的移动方向与 SRAS 相反。</b>"),
 ("<b>SRAS decreases</b> (negative supply shock) → <b>SRPC shifts right / increases</b>: inflation↑ <u>and</u> unemployment↑ at the same time = stagflation.", "<b>SRAS 减少</b>（负向供给冲击）→ <b>SRPC 右移</b>：通胀和失业<u>同时</u>上升 = 滞胀。"),
 ("<b>SRAS increases</b> (positive supply shock) → <b>SRPC shifts left / decreases</b>: inflation↓ <u>and</u> unemployment↓.", "<b>SRAS 增加</b>（正向供给冲击）→ <b>SRPC 左移</b>：通胀和失业<u>同时</u>下降。"),
 ("SRAS shifters <b>T.I.E</b>: Technology/productivity, Input prices, Expectations about inflation.", "SRAS 的移动因素 <b>T.I.E</b>：技术/生产率、投入品价格、通胀预期。"),
 ("Example from class: “Expectation that inflation is going to kick in” → workers demand higher wages → SRAS shifts left → SRPC shifts right.", "课堂例子：“预期通胀即将到来” → 工人要求更高工资 → SRAS 左移 → SRPC 右移。"),
])}
{FIG([(g_supply_shock(), "AD-AS: SRAS shifts left (e.g., oil price↑).", "AD-AS 图：SRAS 左移（如油价上涨）。"),
      (g_pc_shift(), "Phillips curve: SRPC1 → SRPC2 (right).", "菲利普斯曲线：SRPC 右移。")])}
{TABLE(["Event 事件", "SRAS", "SRPC", "Why 原因"], [
 ["Oil / raw-material prices↑ 油价、原材料↑", "Left 左移", "Right 右移", "Costs↑ → less output at every PL<br><span class='cn'>成本上升 → 每个价格水平下产量减少</span>"],
 ["Nominal wages↑ 名义工资↑", "Left 左移", "Right 右移", "Labor is the biggest input cost<br><span class='cn'>劳动力是最大的投入成本</span>"],
 ["Expected inflation↑ 预期通胀↑", "Left 左移", "Right 右移", "Workers and firms raise wages/prices in advance<br><span class='cn'>工人和企业提前提高工资和价格</span>"],
 ["Productivity / technology↑ 生产率↑", "Right 右移", "Left 左移", "Same inputs produce more<br><span class='cn'>同样的投入生产更多</span>"],
 ["Input prices↓ 投入品价格↓", "Right 右移", "Left 左移", "Costs↓<br><span class='cn'>成本下降</span>"],
])}

{H3("2.4 Shift of LRPC = NRU Changes", "LRPC 平移 = 自然失业率变化")}
{BL([
 ("LRPC shifts <b>only when the natural rate of unemployment changes</b> (frictional or structural). <b>AD changes never shift LRPC</b>; cyclical unemployment only moves the economy along SRPC.", "LRPC <b>只有在自然失业率变化时才移动</b>（摩擦性或结构性失业变化）。<b>AD 变化永远不会移动 LRPC</b>；周期性失业只是沿 SRPC 移动。"),
 ("<b>LRPC shifts right / increases (NRU↑)</b>: longer job searches (frictional↑), higher minimum wage, skills mismatch, manufacturing automation that leaves workers' skills obsolete (structural↑).", "<b>LRPC 右移（NRU↑）</b>：找工作时间变长（摩擦性↑）、最低工资提高、技能与岗位不匹配、自动化使工人技能过时（结构性↑）。"),
 ("<b>LRPC shifts left / decreases (NRU↓)</b>: job-training programs, faster job matching (better job-search websites), shorter time to find a job.", "<b>LRPC 左移（NRU↓）</b>：职业培训计划、更快的岗位匹配（更好的求职网站）、找工作时间缩短。"),
 ("LRPC mirrors LRAS: a lower NRU usually means higher potential output (LRAS right, LRPC left).", "LRPC 与 LRAS 对应：自然失业率下降通常意味着潜在产出上升（LRAS 右移，LRPC 左移）。"),
])}
{FIG([(g_lrpc_shift(), "NRU rises → LRPC shifts right.", "自然失业率上升 → LRPC 右移。")])}

{H3("2.5 Long-Run Adjustment on the Phillips Curve", "菲利普斯曲线上的长期调整")}
{B("Start at A on LRPC. AD↑ moves the economy up to B (U &lt; NRU, higher inflation). People then expect the higher inflation and demand higher nominal wages → SRAS shifts left → SRPC shifts right until unemployment is back at the NRU, now with higher inflation. Conversely, after an AD decrease, wages fall over time → SRAS shifts right → SRPC shifts left. <b>In the long run the economy is always on the LRPC.</b>",
   "从 LRPC 上的 A 点出发。AD↑ 让经济移动到 B（失业 &lt; NRU，通胀更高）。之后人们预期通胀更高，要求更高的名义工资 → SRAS 左移 → SRPC 右移，直到失业回到 NRU，但通胀更高。反过来，AD 下降后工资逐渐下降 → SRAS 右移 → SRPC 左移。<b>长期来看经济总是在 LRPC 上。</b>")}
{BOX(B("<b>Common mistakes</b>: (1) An AD change only moves the economy <i>along</i> SRPC — it does not shift SRPC or LRPC. (2) Higher nominal wages shift SRPC right but leave LRPC unchanged (5.1 MCQ #9 = c). (3) A positive supply shock lowers <b>both</b> inflation and unemployment (SRPC shifts left). (4) “Size of stock” is an AD factor, not an SRAS factor.",
       "<b>易错点</b>：(1) AD 变化只是<i>沿</i> SRPC 移动，不会移动 SRPC 或 LRPC。(2) 名义工资上升使 SRPC 右移，LRPC 不变（5.1 MCQ 第 9 题选 c）。(3) 正向供给冲击让通胀<b>和</b>失业都下降（SRPC 左移）。(4) “Size of stock（股市规模）”是 AD 因素，不是 SRAS 因素。"), "warn")}
{B("<b>Class discussion — is the Phillips curve still relevant?</b> Fed Chair remarks shown in class: inflation has eased; the goal is 2%; with an appropriate recalibration the economy and labor market can stay strong while inflation keeps falling. A clip of AOC questioning the “Phillips curve fairy tale” raised whether the short-run trade-off still holds.",
   "<b>课堂讨论：菲利普斯曲线还适用吗？</b>课上展示的美联储主席讲话：通胀已经缓和，目标是 2%，适当调整政策后经济和劳动力市场可以保持强劲，同时通胀继续下降。AOC 质疑“菲利普斯曲线童话”的视频引出了一个问题：短期取舍关系是否仍然成立？")}
</div>
"""
