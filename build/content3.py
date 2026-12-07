from lib import *


def Q(num, stem_en, stem_cn, opts, ans, exp_en, exp_cn, extra=""):
    o = ""
    if opts:
        o = "<ol class='opts'>" + "".join(f"<li>{e} <span class='cn'>（{c}）</span></li>" for e, c in opts) + "</ol>"
    return (f"<div class='q'><div class='stem'>{num}. {stem_en}</div><div class='stem-cn'>{stem_cn}</div>{extra}{o}"
            f"<div class='ansline'>Answer 答案：<span class='ans'>{ans}</span></div>"
            f"<div class='exp'><span class='en'>{exp_en}</span><span class='cn'>{exp_cn}</span></div></div>")


def T3(head, rows):
    return TABLE(head, rows).replace("<table class=\"\">", "<table style='width:78%'>")


# ======================== 7. QUEST PREP ========================
S6 = f"""
<div class="page">
{H2("Quest Prep — Fully Solved", "Quest 复习卷逐题详解", "7 ·")} <span class="tag my">no official key · my worked answers 原卷无答案，以下为我的解答</span>
{B("“Prep for Quest” is the review sheet your teacher made for the Group Quest, so it is the closest thing to the real quest. There is no answer key; each answer below is worked out from the rules in the lessons, with a reason for every option.",
   "“Prep for Quest” 是老师专门为小组 Quest 出的复习卷，最接近真实考试。它没有答案卷，下面每题都按课件规则推导，并解释每个选项。")}
{H3("Section 1 · The Phillips Curve", "第一部分：菲利普斯曲线")}
{B("First draw a correctly labeled AD-SRAS-LRAS graph and a correctly labeled Phillips curve (SRPC + vertical LRPC at the NRU; inflation on the vertical axis, unemployment on the horizontal axis).",
   "先画一张标注正确的 AD-SRAS-LRAS 图和一张菲利普斯曲线图（SRPC + 在 NRU 处垂直的 LRPC；纵轴通胀率，横轴失业率）。")}
{Q(1, "Which of the following would cause a movement toward higher unemployment and lower inflation rates?", "下列哪项会导致经济向“更高失业、更低通胀”的方向移动？",
   [("An increase in government spending", "政府支出增加"), ("A decrease in personal income taxes", "个人所得税减少"), ("A decrease in wealth levels", "财富水平下降"), ("An increase in the price of oil, an input", "投入品石油价格上涨"), ("An increase in consumer confidence", "消费者信心增强")],
   "C", "Higher unemployment + lower inflation = moving down/right along SRPC = AD decreases. A fall in wealth lowers consumption → AD↓. A, B, E raise AD (wrong direction). D is an SRAS shock: SRPC shifts right, so inflation and unemployment both rise.",
   "“失业↑、通胀↓”= 沿 SRPC 向右下移动 = AD 下降。财富减少 → 消费↓ → AD↓。A、B、E 都使 AD 上升（方向反了）。D 是 SRAS 冲击，会让 SRPC 右移，通胀和失业同时上升。")}
{Q(2, "Which of the following would cause a movement towards higher inflation and lower unemployment rates?", "下列哪项会导致经济向“更高通胀、更低失业”的方向移动？",
   [("An increase in personal income taxes", "个人所得税增加"), ("An increase in net exports", "净出口增加"), ("A large size of stock", "股市规模很大"), ("An increase in labor productivity", "劳动生产率提高"), ("Two or more right answers", "两个或更多正确答案")],
   "E", "We need AD to rise. B (NX↑) raises AD directly; C (large stock market = the S in P.E.W.S) raises wealth and spending → AD↑. So two answers are right. A lowers AD. D raises SRAS, which shifts SRPC left (lower inflation and lower unemployment), not a movement along it.",
   "需要 AD 上升。B（净出口↑）直接使 AD↑；C（股市规模大 = P.E.W.S 中的 S）使财富和支出增加 → AD↑。所以有两个正确答案。A 使 AD↓。D 使 SRAS↑，是 SRPC 左移（通胀和失业都下降），不是沿曲线移动。")}
{Q(3, "All of the following would shift the short-run Phillips curve to the left EXCEPT", "以下各项都会使短期菲利普斯曲线左移，除了：",
   [("A decrease in the price of wages, a key input", "关键投入品工资下降"), ("An increase in worker productivity", "工人生产率提高"), ("A decrease in nominal wages", "名义工资下降"), ("An increase in the short-run aggregate supply curve of that nation", "该国短期总供给增加"), ("An increase in expected inflation", "预期通胀上升")],
   "E", "SRPC shifts left when SRAS increases. A–D all increase SRAS (lower costs or higher productivity). Higher expected inflation makes workers demand higher wages → SRAS decreases → SRPC shifts RIGHT, so E is the exception.",
   "SRAS 增加时 SRPC 左移。A–D 都使 SRAS 增加（成本更低或生产率更高）。预期通胀上升 → 工人要求更高工资 → SRAS 减少 → SRPC <b>右</b>移，所以 E 是例外。")}
{Q(4, "All of the following would shift the short-run Phillips curve to the right EXCEPT", "以下各项都会使短期菲利普斯曲线右移，除了：",
   [("An increase in nominal wages", "名义工资上升"), ("A decrease in the cost of raw materials", "原材料成本下降"), ("A decrease in technology", "技术水平下降"), ("A decrease in the short-run aggregate supply curve of that nation", "该国短期总供给减少"), ("An increase in expected inflation", "预期通胀上升")],
   "B", "SRPC shifts right when SRAS decreases. A, C, D, E all decrease SRAS. Cheaper raw materials increase SRAS → SRPC shifts LEFT, so B is the exception.",
   "SRAS 减少时 SRPC 右移。A、C、D、E 都使 SRAS 减少。原材料变便宜使 SRAS 增加 → SRPC <b>左</b>移，所以 B 是例外。")}
{Q(5, "Which of the following would cause the long-run Phillips curve to increase?", "下列哪项会使长期菲利普斯曲线增加（右移）？",
   [("An increase in government spending", "政府支出增加"), ("An increase in expected inflation", "预期通胀上升"), ("An increase in the time it takes for workers to find a job", "工人找工作所需时间增加"), ("Expanded government job-training programs", "扩大政府职业培训计划"), ("None of the above", "以上都不是")],
   "C", "LRPC shifts right only when the natural rate of unemployment rises. Longer job searches raise frictional unemployment → NRU↑. A is an AD change (movement along SRPC). B shifts SRPC, not LRPC. D lowers structural unemployment → LRPC shifts left.",
   "只有自然失业率上升，LRPC 才右移。找工作时间变长 → 摩擦性失业↑ → NRU↑。A 是 AD 变化（沿 SRPC 移动）。B 移动的是 SRPC 而不是 LRPC。D 降低结构性失业 → LRPC 左移。")}
{Q(6, "Which of the following would cause the long-run Phillips curve to decrease?", "下列哪项会使长期菲利普斯曲线减少（左移）？",
   [("An increase in the minimum wage", "提高最低工资"), ("A decrease in aggregate demand", "总需求减少"), ("An increase in the money supply", "货币供给增加"), ("A widespread job-training program that helps match workers' skills to the jobs available", "帮助工人技能与岗位匹配的大规模职业培训"), ("None of the above", "以上都不是")],
   "D", "LRPC shifts left when the NRU falls. Job training reduces structural unemployment (skills mismatch) → NRU↓. A raises the NRU (shifts right). B and C are AD changes → only movements along SRPC.",
   "NRU 下降时 LRPC 左移。职业培训减少结构性失业（技能错配）→ NRU↓。A 使 NRU 上升（右移）。B 和 C 是 AD 变化，只会沿 SRPC 移动。")}

{H3("Section 2 · Balance of Payments", "第二部分：国际收支")}
{Q(7, "Use the Econland table to calculate (a) the Current Account and (b) the Capital Financial Account.", "用 Econland 的表格计算 (a) 经常账户和 (b) 资本与金融账户。", None,
   "CA = −$110 (deficit); CFA = +$110 (surplus)", "CA = exports 630 − imports 700 + income earned 50 − income paid 90 = −110. CFA = foreign purchases of bonds 210 + Japanese plant 60 − Econland factory abroad 40 − residents buying foreign stock 120 = +110. They sum to zero, as they must. (Full table in Part 3.4.)",
   "CA = 出口 630 − 进口 700 + 收到的投资收入 50 − 支付的投资收入 90 = −110。CFA = 外国人买国债 210 + 日本建厂 60 − 本国在海外建厂 40 − 本国居民买外国股票 120 = +110。两者之和为 0，符合规律。（完整表格见 3.4。）")}
{Q(8, "Which of the following transactions would be recorded as a credit in the United States' capital and financial account?", "下列哪笔交易会记为美国资本与金融账户的贷方？",
   [("A U.S. resident buys bonds issued by the Japanese government", "美国居民买日本政府债券"), ("A German company buys a factory in Ohio", "德国公司买下俄亥俄州的一家工厂"), ("A U.S. car dealership imports cars from South Korea", "美国汽车经销商从韩国进口汽车"), ("A U.S. firm receives dividends from its subsidiary in Canada", "美国公司从加拿大子公司收到股息"), ("An American tourist pays for a hotel stay in Italy", "美国游客在意大利付酒店费")],
   "B", "A foreigner buying a U.S. asset (FDI) = capital inflow = CFA credit. A is a capital outflow (CFA debit). C and E are imports (CA debits). D is investment income (CA credit, not CFA).",
   "外国人购买美国资产（FDI）= 资本流入 = CFA 贷方。A 是资本流出（CFA 借方）。C 和 E 是进口（CA 借方）。D 是投资收入（CA 贷方，不属于 CFA）。")}
{Q(9, "Suppose foreign firms sharply reduce their foreign direct investment in the United States. All else equal, what happens to the U.S. capital and financial account, the international value of the dollar, and the U.S. current account?", "假设外国企业大幅减少对美国的直接投资。其他条件不变，美国资本与金融账户、美元国际价值和美国经常账户会怎样变化？",
   [("CFA decreases, dollar depreciates, CA increases", "CFA 下降，美元贬值，CA 上升"), ("CFA increases, dollar appreciates, CA decreases", "CFA 上升，美元升值，CA 下降"), ("CFA decreases, dollar appreciates, CA decreases", "CFA 下降，美元升值，CA 下降"), ("CFA decreases, dollar depreciates, CA decreases", "CFA 下降，美元贬值，CA 下降"), ("CFA increases, dollar depreciates, CA increases", "CFA 上升，美元贬值，CA 上升")],
   "A", "Less FDI = less capital inflow → CFA balance falls. Foreigners need fewer dollars → demand for $ falls → the dollar depreciates. A cheaper dollar makes U.S. exports cheaper and imports dearer → NX↑ → CA balance rises. This also keeps CA + CFA = 0. B, E have CFA rising (wrong); C, D break CA + CFA = 0.",
   "FDI 减少 = 资本流入减少 → CFA 余额下降。外国人需要的美元减少 → 美元需求下降 → 美元贬值。美元变便宜 → 美国出口更便宜、进口更贵 → 净出口↑ → CA 余额上升。这也保持了 CA + CFA = 0。B、E 说 CFA 上升（错）；C、D 违反 CA + CFA = 0。")}

{H3("Section 3 · ForEx", "第三部分：外汇市场")}
{Q(10, "If a United States company buys steel from Brazil, there would be an increase in which of the following in the foreign exchange market?", "如果一家美国公司从巴西购买钢材，外汇市场上下列哪项会增加？",
   [("Demand for U.S. dollars and supply of Brazilian reals", "美元需求和巴西雷亚尔供给"), ("Demand for both U.S. dollars and Brazilian reals", "美元和雷亚尔的需求"), ("Supply of U.S. dollars and demand for Brazilian reals", "美元供给和雷亚尔需求"), ("Supply of both U.S. dollars and Brazilian reals", "美元和雷亚尔的供给"), ("International value of the U.S. dollar relative to the real", "美元相对雷亚尔的国际价值")],
   "C", "Q1: which currency is needed to buy Brazilian steel? Reals → demand for reals↑. Q2: what is supplied to get reals? Dollars → supply of dollars↑. Since the supply of dollars rises, the dollar depreciates, so E is wrong.",
   "问题 1：买巴西钢材需要哪种货币？雷亚尔 → 雷亚尔需求↑。问题 2：拿什么去换？美元 → 美元供给↑。美元供给增加会使美元贬值，所以 E 错。")}
{Q(11, "Which of the following would cause the United States dollar to decrease in value compared to the euro?", "下列哪项会使美元相对欧元贬值？",
   [("An increase in interest rates in the United States", "美国利率上升"), ("An increase in the reserve requirement in the United States", "美国提高法定准备金率"), ("An increase in European demand for American goods and services", "欧洲对美国商品和服务的需求增加"), ("A contractionary monetary policy in the U.S.", "美国实施紧缩性货币政策"), ("The Federal Reserve purchases bonds on the open market", "美联储在公开市场买入债券")],
   "E", "Buying bonds raises the money supply → U.S. interest rates fall → investors move money out of the U.S. → supply of dollars↑ → dollar depreciates. A, B and D all raise U.S. interest rates (dollar appreciates). C raises demand for dollars (appreciates).",
   "买债券 → 货币供给↑ → 美国利率下降 → 资金流出美国 → 美元供给↑ → 美元贬值。A、B、D 都使美国利率上升（美元升值）。C 使美元需求增加（升值）。")}
{Q(12, "An appreciation of the U.S. dollar in foreign exchange markets will result in which of the following?", "美元在外汇市场升值会导致什么结果？", None, "D",
   "A stronger dollar makes U.S. goods more expensive for foreigners and foreign goods cheaper for Americans → exports↓, imports↑ → NX decreases → AD decreases → output falls → unemployment increases.",
   "美元走强 → 美国商品对外国人更贵、外国商品对美国人更便宜 → 出口↓、进口↑ → 净出口下降 → AD 下降 → 产出下降 → 失业上升。",
   T3(["", "Net Exports 净出口", "AD 总需求", "Unemployment 失业"], [["a", "Increase", "Increase", "Increase"], ["b", "Increase", "Decrease", "Decrease"], ["c", "Decrease", "Increase", "Decrease"], ["<b>d</b>", "<b>Decrease</b>", "<b>Decrease</b>", "<b>Increase</b>"], ["e", "Decrease", "Decrease", "Decrease"]]))}
{Q(13, "Canada has a banking system with limited reserves. If the central bank of Canada decreases its money supply, how will Canada's inflation rate, the international value of the Canadian dollar and Canada's short-run unemployment rate change?", "加拿大是有限准备金体系。如果加拿大央行减少货币供给，加拿大的通胀率、加元国际价值和短期失业率会怎样变化？", None, "C",
   "MS↓ → interest rates↑ → (1) investment↓ → AD↓ → inflation decreases and unemployment increases; (2) higher Canadian rates attract foreign capital → demand for Canadian dollars↑ → the Canadian dollar appreciates.",
   "货币供给↓ → 利率↑ → (1) 投资↓ → AD↓ → 通胀下降、失业上升；(2) 加拿大利率更高吸引外国资本 → 加元需求↑ → 加元升值。",
   T3(["", "Inflation 通胀", "Int'l value 国际价值", "SR unemployment 短期失业"], [["a", "Increase", "Appreciate", "Decrease"], ["b", "Decrease", "Depreciate", "Increase"], ["<b>c</b>", "<b>Decrease</b>", "<b>Appreciate</b>", "<b>Increase</b>"], ["d", "Increase", "Depreciate", "Decrease"], ["e", "No change", "Appreciate", "Decrease"]]))}
</div>

<div class="page">
{H3("Section 3 FRQ (#14) · UK and Sweden", "第三部分简答题（第 14 题）：英国与瑞典")} <span class="tag my">model answer 参考答案</span>
{B("<b>Prompt</b>: Assume the United Kingdom and Sweden are trading partners. Draw a correctly labeled graph for the UK pound and the Swedish krona.",
   "<b>题目</b>：假设英国和瑞典是贸易伙伴。画出英镑和瑞典克朗的外汇市场图（标注正确）。")}
{FIG([(g_fx("£/Krona", "Q of Krona", "S+", "D krona", "S krona1", "", "S krona2"), "Market for krona: supply of krona↑ → krona depreciates.", "克朗市场：克朗供给↑ → 克朗贬值。"),
      (g_fx("Krona/£", "Q of Pounds", "D+", "D£1", "S£", "", "D£2"), "Market for pounds: demand for pounds↑ → pound appreciates.", "英镑市场：英镑需求↑ → 英镑升值。")])}
{BL([
 ("<b>(a) Higher income levels are found in Sweden. Show the impact.</b> Higher Swedish incomes → Swedes buy more British goods → they need pounds → <b>demand for pounds shifts right</b>; they pay with krona → <b>supply of krona shifts right</b>.",
  "<b>(a) 瑞典收入水平提高，在图上显示影响。</b>瑞典人收入提高 → 购买更多英国商品 → 需要英镑 → <b>英镑需求右移</b>；他们用克朗去换 → <b>克朗供给右移</b>。"),
 ("<b>(b) What happened to the value of the krona?</b> It <b>depreciates</b> (the pound appreciates).", "<b>(b) 克朗价值怎样变化？</b><b>贬值</b>（英镑升值）。"),
 ("<b>(c) Based on (b), what gap has occurred in Sweden?</b> An <b>inflationary gap</b>: a weaker krona makes Swedish exports cheaper and imports dearer → NX↑ → AD shifts right → real output rises above full employment (Y &gt; YF) and PL rises.",
  "<b>(c) 根据 (b)，瑞典出现了什么缺口？</b><b>通胀缺口</b>：克朗贬值 → 瑞典出口更便宜、进口更贵 → 净出口↑ → AD 右移 → 实际产出高于充分就业水平（Y &gt; YF），价格水平上升。"),
 ("<b>(d) Show this on a correctly labeled Phillips curve.</b> Draw SRPC and a vertical LRPC at the NRU. Mark a point on SRPC to the <b>left</b> of LRPC: unemployment below the NRU, inflation higher than before.",
  "<b>(d) 用菲利普斯曲线显示。</b>画 SRPC 和在 NRU 处垂直的 LRPC。在 SRPC 上、LRPC <b>左侧</b>标一个点：失业低于 NRU，通胀比之前高。"),
 ("<b>(e) Monetary policy tool.</b> The gap is inflationary, so policy must be <b>contractionary</b>. (i) Ample reserves: <b>raise the administered interest rate (IORB)</b>. (ii) Limited reserves: <b>sell government bonds</b> (or raise the discount rate / reserve requirement).",
  "<b>(e) 货币政策工具。</b>这是通胀缺口，所以要用<b>紧缩性</b>政策。(i) 充足准备金：<b>提高管理利率（IORB）</b>。(ii) 有限准备金：<b>在公开市场卖出政府债券</b>（或提高贴现率/准备金率）。"),
 ("<b>(f) Will this move the capital &amp; financial account toward deficit or surplus?</b> <b>Surplus</b>: contractionary policy raises Swedish interest rates → foreign investors buy Swedish financial assets → capital inflow → CFA moves toward surplus (and the krona appreciates, partly reversing the depreciation).",
  "<b>(f) 这会使资本与金融账户趋向逆差还是顺差？</b><b>顺差</b>：紧缩政策提高瑞典利率 → 外国投资者买瑞典金融资产 → 资本流入 → CFA 趋向顺差（同时克朗升值，部分抵消之前的贬值）。"),
])}
{FIG([(g_inflation(), "(c) Inflationary gap in Sweden.", "(c) 瑞典出现通胀缺口。"), (g_pc_point_z(), "(d) Point left of LRPC on SRPC.", "(d) SRPC 上 LRPC 左侧的点。")])}
</div>
"""

# ======================== 8. WHITE BOARD ========================
S7 = f"""
<div class="page">
{H2("Class White-Board Checks", "课堂白板题", "8 ·")}
{Q("WB1 [5.1]", "Assume the government reduces its spending and raises its income taxes in an effort to reduce the budget deficit. The most likely short-run result will be an increase in", "假设政府为减少预算赤字而削减支出并提高所得税。短期内最可能增加的是：",
   [("Inflation", "通胀"), ("The money supply", "货币供给"), ("The price level", "价格水平"), ("The real interest rate", "实际利率"), ("Unemployment", "失业")],
   "E", "Lower G and higher taxes = contractionary fiscal policy → AD↓ → output↓ → firms lay off workers → unemployment↑ (down/right along SRPC). Inflation and the price level fall. Less government borrowing actually lowers the real interest rate. The money supply is set by the central bank, not fiscal policy.",
   "减少政府支出 + 加税 = 紧缩性财政政策 → AD↓ → 产出↓ → 企业裁员 → 失业↑（沿 SRPC 向右下）。通胀和价格水平下降。政府借款减少反而会降低实际利率。货币供给由央行决定，与财政政策无关。")}
{Q("WB2 [5.1]", "Which of the following is true about the Phillips curve?", "关于菲利普斯曲线，下列哪项正确？",
   [("A change in aggregate demand does not cause a movement along the SRPC.", "AD 变化不会造成沿 SRPC 的移动"), ("A change in aggregate demand does not shift the LRPC.", "AD 变化不会移动 LRPC"), ("The LRPC shows the trade-off between unemployment and inflation but the SRPC does not.", "LRPC 显示失业与通胀的取舍，SRPC 不显示"), ("An increase in SRAS causes a leftward movement along SRPC.", "SRAS 增加导致沿 SRPC 向左移动")],
   "B", "LRPC only moves when the NRU changes, so AD changes cannot shift it. A is false: AD changes are exactly what cause movements along SRPC. C is backwards: the SRPC shows the trade-off, the vertical LRPC shows none. D is false: an SRAS increase shifts the whole SRPC left; it is not a movement along the curve.",
   "LRPC 只在 NRU 变化时移动，所以 AD 变化不能移动它。A 错：AD 变化正是造成沿 SRPC 移动的原因。C 说反了：SRPC 显示取舍关系，垂直的 LRPC 没有取舍。D 错：SRAS 增加使整条 SRPC 左移，不是沿曲线移动。")}
{Q("WB3 [4.2]", "Which of the following transactions would increase the current account surplus in Japan's balance of payments?", "下列哪笔交易会增加日本国际收支中的经常账户顺差？",
   [("A Japanese investor buys stocks in a Japanese company.", "日本投资者买日本公司股票"), ("A Canadian buys stocks in a Japanese company.", "加拿大人买日本公司股票"), ("A Japan-based company buys equipment from Germany.", "日本公司从德国购买设备"), ("A French citizen works at a Japanese company in Paris.", "法国公民在巴黎的日本公司工作"), ("A Japan-based company sells roasted coffee to Canada.", "日本公司向加拿大出售烘焙咖啡")],
   "E", "Selling coffee to Canada is a Japanese export → CA credit. A is a domestic transaction (not in BOP). B is a foreign purchase of a Japanese asset → CFA, not CA. C is an import → CA debit. D happens inside France (French worker paid in Paris) and does not add a Japanese export.",
   "向加拿大卖咖啡是日本的出口 → 经常账户贷方。A 是国内交易（不计入国际收支）。B 是外国人买日本资产 → 属于 CFA，不是 CA。C 是进口 → CA 借方。D 发生在法国境内，并不构成日本的出口。")}
{Q("WB4 [4.2]", "Which of the following would decrease United States net exports to South Korea?", "下列哪项会减少美国对韩国的净出口？",
   [("South Korean computer companies sell more computers to the U.S.", "韩国电脑公司向美国卖更多电脑"), ("South Korean insurance companies provide fewer services to the U.S.", "韩国保险公司向美国提供更少服务"), ("South Koreans spend more vacations in the United States.", "韩国人更多到美国度假"), ("U.S. banks provide more banking services to South Korea.", "美国银行向韩国提供更多银行服务"), ("None of the above", "以上都不是")],
   "A", "More Korean computers sold to the U.S. = more U.S. imports → NX = X − M falls. B means fewer U.S. imports (NX↑). C is tourism spending in the U.S. = a U.S. service export (NX↑). D is a U.S. service export (NX↑).",
   "韩国向美国卖更多电脑 = 美国进口增加 → 净出口（X − M）下降。B 意味着美国进口减少（NX↑）。C 是韩国人在美国的旅游消费 = 美国出口服务（NX↑）。D 是美国出口服务（NX↑）。")}
{Q("WB5 [4.2]", "Which of the following transactions is recorded as a credit entry in a nation's capital and financial account?", "下列哪笔交易记为一国资本与金融账户的贷方？",
   [("Imports of computers used by domestic businesses", "国内企业进口电脑"), ("The interest earned by the nation on foreign financial assets", "本国在外国金融资产上赚的利息"), ("The sale of common stock to foreign households", "向外国家庭出售普通股"), ("The nation's purchases of consumer goods from foreign firms", "本国从外国企业购买消费品"), ("The nation's purchases of accounting services from foreign firms", "本国从外国企业购买会计服务")],
   "C", "Selling stock to foreigners brings money in for an asset = financial capital inflow = CFA credit. A, D and E are imports (CA debits). B is investment income — it is in the current account, not the CFA.",
   "把股票卖给外国人 = 出售资产换来资金流入 = 金融资本流入 = CFA 贷方。A、D、E 都是进口（CA 借方）。B 是投资收入，属于经常账户，不属于 CFA。")}
{Q("WB6 [4.2]", "(Based on a table) Which of the following describes the balance in the current account and in the capital and financial account?", "（根据表格）下列哪项描述了经常账户和资本与金融账户的余额？",
   [("CA surplus and CFA surplus", "CA 顺差，CFA 顺差"), ("CA deficit and CFA surplus", "CA 逆差，CFA 顺差"), ("CA surplus and CFA deficit", "CA 顺差，CFA 逆差")],
   "B", "Because CA + CFA = 0, the two accounts must have opposite signs, so A is impossible. In the slide's table imports exceeded exports, giving a CA deficit and therefore a CFA surplus.",
   "因为 CA + CFA = 0，两个账户必须一正一负，所以 A 不可能。课件表格中进口大于出口，CA 为逆差，所以 CFA 为顺差。")}
{Q("WB7 [5.4]", "Assume the banking system has limited reserves and the economy is in long-run equilibrium. An increase in the money supply will affect unemployment in the short run and in the long run in which of the following ways?", "假设银行体系为有限准备金，经济处于长期均衡。货币供给增加对短期和长期失业有何影响？",
   [("Decrease in the short run and decrease in the long run", "短期下降，长期下降"), ("Increase in the short run and increase in the long run", "短期上升，长期上升"), ("No change in the short run; remains at the natural rate in the long run", "短期不变，长期保持在自然失业率"), ("Increase above the NRU in the short run and decrease back to the NRU in the long run", "短期升到 NRU 以上，长期回落到 NRU"), ("Decrease below the NRU in the short run and increase back to the NRU in the long run", "短期降到 NRU 以下，长期回升到 NRU")],
   "E", "More money → lower interest rates → AD↑ → output above YF and unemployment below the NRU in the short run. In the long run wages rise, SRAS shifts left and output returns to YF, so unemployment returns to the NRU (monetary neutrality). A ignores the long-run return; B and D have the wrong direction; C ignores the short-run effect.",
   "货币增加 → 利率下降 → AD↑ → 短期产出高于 YF，失业低于 NRU。长期工资上涨，SRAS 左移，产出回到 YF，失业回到 NRU（货币中性）。A 忽略了长期回归；B 和 D 方向错误；C 忽略了短期效果。")}
{H3("BOP Video Questions (self-check)", "国际收支视频问题（自测）")}
{BL([
 ("What is the balance of payments, and what are its two main components? → A summary of a country's transactions with other countries; CA and CFA.", "什么是国际收支？两个主要组成部分是什么？→ 一国与外国交易的汇总；经常账户和资本与金融账户。"),
 ("What transactions are in the current account? → Exports and imports of goods and services, investment income, unilateral transfers (aid, remittances).", "经常账户包括哪些交易？→ 商品和服务的进出口、投资收入、单方面转移（援助、侨汇）。"),
 ("Capital inflow vs. outflow? → Inflow: foreigners buy our assets (CFA credit). Outflow: we buy foreign assets (CFA debit).", "资本流入和流出的区别？→ 流入：外国人买本国资产（CFA 贷方）；流出：本国人买外国资产（CFA 借方）。"),
 ("Trade surplus vs. trade deficit? → Surplus: exports &gt; imports; deficit: exports &lt; imports.", "贸易顺差和逆差？→ 顺差：出口 &gt; 进口；逆差：出口 &lt; 进口。"),
 ("Why must the two accounts balance? → Money paid abroad comes back to buy either goods/services or assets; a surplus in one means a deficit in the other.", "为什么两个账户必须平衡？→ 付给外国的钱最终要么用来买商品服务，要么用来买资产；一个账户顺差，另一个就逆差。"),
], ordered=True)}
</div>
"""
