from lib import *
from content3 import Q, T3

AK = '<span class="tag ak">official key 官方答案</span>'
MY = '<span class="tag my">no key · my answers 无答案卷，我的解答</span>'

S8 = f"""
<div class="page">
{H2("Practice Sets with Answers", "各份练习题与答案", "9 ·")}
{B("Green tag = answer taken from the teacher's answer key (the option marked in red). Orange tag = the worksheet had no key, so the answer is mine.",
   "绿色标签 = 答案来自老师答案卷（标红的选项）；橙色标签 = 原卷没有答案卷，是我的解答。")}
{H3("9.1 Lesson 5.1 Phillips Curve — MCQ #1", "5.1 菲利普斯曲线选择题 #1")} {AK}
{Q(1, "According to the short-run Phillips curve, there is a trade-off between", "根据短期菲利普斯曲线，下列哪两者之间存在取舍？",
   [("interest rates and inflation", "利率与通胀"), ("the growth of the money supply and interest rates", "货币供给增长与利率"), ("unemployment and economic growth", "失业与经济增长"), ("inflation and unemployment", "通胀与失业"), ("economic growth and interest rates", "经济增长与利率")],
   "D", "The SRPC is drawn with inflation on one axis and unemployment on the other; it slopes down, so lowering one raises the other. The other pairs are not what the Phillips curve measures.",
   "SRPC 的两个坐标轴就是通胀率和失业率，曲线向下倾斜，降低一个就会提高另一个。其他组合都不是菲利普斯曲线描述的关系。")}
{Q(2, "Which of the following is true of the long-run Phillips curve?", "关于长期菲利普斯曲线，下列哪项正确？",
   [("It will shift if there is a change in aggregate demand", "AD 变化时它会移动"), ("It represents an indirect relationship between inflation and unemployment", "表示通胀与失业的反向关系"), ("It represents a direct relationship between inflation and unemployment", "表示通胀与失业的正向关系"), ("It is vertical at the natural rate of unemployment", "在自然失业率处垂直"), ("It represents the cyclical rate of unemployment", "表示周期性失业率")],
   "D", "In the long run expectations adjust, so unemployment returns to the NRU whatever the inflation rate → a vertical line. A: AD changes never shift LRPC. B describes the SRPC. C: no positive relationship. E: the LRPC is at the natural rate, where cyclical unemployment is zero.",
   "长期中预期会调整，无论通胀多少，失业都回到 NRU → 一条垂直线。A：AD 变化不会移动 LRPC。B 描述的是 SRPC。C：不存在正向关系。E：LRPC 位于自然失业率处，此时周期性失业为零。")}
{Q(3, "Which of the following is true of the Phillips curve?", "关于菲利普斯曲线，下列哪项正确？",
   [("It is vertical in the short run, but upward sloping in the long run.", "短期垂直，长期向上倾斜"), ("It is upward sloping in the short run, but downward sloping in the long run.", "短期向上倾斜，长期向下倾斜"), ("It is downward sloping in the short run, but vertical in the long run.", "短期向下倾斜，长期垂直"), ("It shows trade-offs between unemployment and inflation in the long run but not in the short run.", "长期有取舍，短期没有"), ("It is upward sloping in both runs if inflation is anticipated correctly.", "如果通胀被正确预期，短期和长期都向上倾斜")],
   "C", "SRPC slopes down (short-run trade-off); LRPC is vertical (no long-run trade-off). Every other option gets a shape or the timing backwards.",
   "SRPC 向下倾斜（短期有取舍）；LRPC 垂直（长期无取舍）。其他选项不是形状错就是短期长期说反了。")}
{Q(4, "According to the short-run Phillips curve, as the inflation rate decreases", "根据短期菲利普斯曲线，当通胀率下降时：",
   [("The unemployment rate increases", "失业率上升"), ("The labor force participation rate increases", "劳动参与率上升"), ("The government budget deficit increases", "政府预算赤字增加"), ("Real gross domestic product increases", "实际 GDP 增加"), ("Nominal wages decrease", "名义工资下降")],
   "A", "Moving down along SRPC means lower inflation together with higher unemployment (an AD decrease). Real GDP would fall, not rise (D). The other options are not shown by the Phillips curve.",
   "沿 SRPC 向下移动 = 通胀降低、失业升高（AD 下降）。实际 GDP 会下降而不是上升（D 错）。其他选项不是菲利普斯曲线描述的内容。")}
{Q(5, "An increase in aggregate demand will cause which of the following?", "总需求增加会导致什么？",
   [("A movement along a given short-run Phillips curve", "沿既定的 SRPC 移动"), ("The long-run Phillips curve to become horizontal", "LRPC 变为水平"), ("The short-run Phillips curve to shift to the left", "SRPC 左移"), ("The long-run Phillips curve to shift to the right", "LRPC 右移"), ("The long-run Phillips curve to shift to the left", "LRPC 左移")],
   "A", "AD changes cause movements along SRPC (up/left here). SRPC shifts only with SRAS; LRPC shifts only with the NRU; it never becomes horizontal.",
   "AD 变化造成沿 SRPC 的移动（这里是向左上）。SRPC 只随 SRAS 移动；LRPC 只随 NRU 移动，也不会变成水平。")}
{Q(6, "Which of the following will cause a movement from point X to point Y along the short-run Phillips curve shown in the graph (X → Y: up and to the left)?", "下列哪项会使经济沿图中的 SRPC 从 X 点移动到 Y 点（向左上：通胀↑、失业↓）？",
   [("An increase in the expected inflation rate", "预期通胀率上升"), ("An increase in the policy rate", "政策利率上升"), ("An increase in government spending", "政府支出增加"), ("An increase in input costs", "投入成本上升"), ("An increase in income taxes", "所得税增加")],
   "C", "Up/left along SRPC = AD increases. Higher G raises AD. A and D shift SRPC right (SRAS shocks). B and E lower AD (move down/right).",
   "沿 SRPC 向左上 = AD 增加。政府支出增加使 AD 上升。A 和 D 使 SRPC 右移（SRAS 冲击）。B 和 E 使 AD 下降（向右下移动）。")}
{Q(7, "A leftward shift of the short-run Phillips curve is most likely due to", "短期菲利普斯曲线左移最可能是因为：",
   [("An increase in nominal wages", "名义工资上升"), ("A decrease in worker productivity", "工人生产率下降"), ("A decrease in the price of oil", "油价下降"), ("An increase in government spending", "政府支出增加"), ("An increase in consumption spending", "消费支出增加")],
   "C", "SRPC shifts left when SRAS increases. Cheaper oil lowers production costs → SRAS↑. A and B decrease SRAS (SRPC right). D and E are AD changes (movement along SRPC).",
   "SRAS 增加时 SRPC 左移。油价下降 → 生产成本降低 → SRAS↑。A 和 B 使 SRAS 减少（SRPC 右移）。D 和 E 是 AD 变化（沿 SRPC 移动）。")}
{Q(8, "Which of the following would cause a shift in the short-run Phillips curve? I. A decrease in the price of a key input　II. An increase in real wealth　III. An increase in the expectation of inflation", "下列哪些会使 SRPC 平移？I. 关键投入品价格下降　II. 实际财富增加　III. 通胀预期上升",
   [("I only", "仅 I"), ("II only", "仅 II"), ("III only", "仅 III"), ("I and II only", "仅 I 和 II"), ("I and III only", "仅 I 和 III"), ("II and III only", "仅 II 和 III"), ("I, II, and III", "I、II、III")],
   "E (I and III only)", "I and III are SRAS factors (Input prices, Expectations of inflation — the I and E of T.I.E), so they shift SRPC. II (wealth) is an AD factor → only a movement along SRPC.",
   "I 和 III 是 SRAS 因素（T.I.E 中的投入品价格 I 和通胀预期 E），所以会使 SRPC 平移。II（财富）是 AD 因素 → 只会沿 SRPC 移动。")}
{Q(9, "How will an increase in nominal wages affect the short-run Phillips curve and the long-run Phillips curve?", "名义工资上升如何影响 SRPC 和 LRPC？", None,
   "c — SRPC shifts to the right; LRPC no change", "Higher nominal wages raise costs → SRAS↓ → SRPC shifts right. Wages do not change the natural rate of unemployment, so the LRPC does not move.",
   "名义工资上升 → 成本上升 → SRAS↓ → SRPC 右移。工资不改变自然失业率，所以 LRPC 不动。",
   T3(["", "SRPC", "LRPC"], [["a", "Shift right", "Shift right"], ["b", "Shift right", "Shift left"], ["<b>c</b>", "<b>Shift right</b>", "<b>No change</b>"], ["d", "Shift left", "Shift left"], ["e", "Shift left", "No change"]]))}

{H3("9.2 Lesson 5.1 Formative MCQs (on the FRQ #1 sheet)", "5.1 形成性评估选择题（FRQ #1 那张卷上）")} {MY}
{Q(1, "Which of the following best describes a movement along the short-run Phillips curve?", "下列哪项最能描述沿 SRPC 的移动？",
   [("A shift in the economy from a high inflation rate to another high inflation rate", "经济从一个高通胀变为另一个高通胀"), ("A change in the trade-off between inflation and unemployment as a result of a change in aggregate demand", "由 AD 变化引起的通胀与失业取舍的变化"), ("A change in the natural rate of unemployment", "自然失业率变化"), ("A change in the long-run aggregate supply curve", "LRAS 变化"), ("An increase in input prices", "投入品价格上升")],
   "B", "Movements along SRPC are caused by AD changes. C and D shift LRPC; E shifts SRPC; A is meaningless.",
   "沿 SRPC 的移动由 AD 变化引起。C 和 D 会移动 LRPC；E 会移动 SRPC；A 没有意义。")}
{Q(2, "If the economy moves downward along the short-run Phillips curve, which of the following is most likely occurring?", "如果经济沿 SRPC 向下移动，最可能发生了什么？",
   [("Inflation increasing, unemployment decreasing — lower cyclical unemployment", "通胀上升、失业下降——周期性失业减少"), ("Inflation decreasing, unemployment increasing — higher cyclical unemployment", "通胀下降、失业上升——周期性失业增加"), ("Inflation and unemployment both increasing", "通胀和失业都上升"), ("Inflation and unemployment both decreasing", "通胀和失业都下降")],
   "B", "Down the SRPC = down/right: lower inflation, higher unemployment, which is extra cyclical unemployment. C and D describe SRPC shifts, not movements along it.",
   "沿 SRPC 向下 = 向右下：通胀降低、失业升高，即周期性失业增加。C 和 D 描述的是 SRPC 平移，不是沿曲线移动。")}
{Q(3, "Starting in long-run equilibrium, which would cause higher inflation but lower unemployment? (mark all that apply) I. An increase in net exports　II. An increase in government spending　III. A decrease in administered rates", "从长期均衡出发，哪些会导致通胀更高、失业更低？（多选）I. 净出口增加　II. 政府支出增加　III. 降低管理利率", None,
   "I, II and III (all three)", "All three raise AD: NX and G are components of AD, and lowering administered rates (ample reserves) is expansionary monetary policy → lower interest rates → I↑. Each moves the economy up/left along SRPC.",
   "三项都使 AD 上升：NX 和 G 是 AD 的组成部分；降低管理利率（充足准备金）是扩张性货币政策 → 利率下降 → 投资↑。每项都使经济沿 SRPC 向左上移动。")}
{Q(4, "An increase or rightward shift in the short-run Phillips curve would BEST be caused by", "SRPC 增加或右移最可能由什么引起？",
   [("A decrease in input prices", "投入品价格下降"), ("A decrease in labor productivity", "劳动生产率下降"), ("An expectation of lower inflation by producers", "生产者预期通胀降低"), ("An expansionary monetary policy", "扩张性货币政策"), ("An expansionary fiscal policy", "扩张性财政政策")],
   "B", "SRPC shifts right when SRAS decreases. Lower productivity → SRAS↓. A and C increase SRAS (SRPC left). D and E are AD changes (movement along SRPC).",
   "SRAS 减少时 SRPC 右移。生产率下降 → SRAS↓。A 和 C 使 SRAS 增加（SRPC 左移）。D 和 E 是 AD 变化（沿 SRPC 移动）。")}
{Q(5, "The long-run Phillips curve could decrease/shift left if ____ or increase/shift right if ____.", "LRPC 在 ____ 时会左移，在 ____ 时会右移。",
   [("Frictional unemployment decreases and structural unemployment increases", "摩擦性失业下降、结构性失业上升"), ("Structural decreases and frictional decreases", "结构性下降、摩擦性下降"), ("Both frictional and structural unemployment increase", "摩擦性和结构性失业都上升"), ("Both frictional and structural unemployment decrease", "摩擦性和结构性失业都下降"), ("Cyclical decreases and cyclical increases", "周期性失业下降、周期性失业上升")],
   "D (shift left when both decrease); shift right when both increase (C)", "The options are worded ambiguously. The rule to know: NRU = frictional + structural. NRU falls → LRPC shifts left; NRU rises → LRPC shifts right. Cyclical unemployment never shifts LRPC, so E is wrong.",
   "这题选项措辞有歧义。需要掌握的规则：NRU = 摩擦性 + 结构性失业。NRU 下降 → LRPC 左移；NRU 上升 → LRPC 右移。周期性失业永远不会移动 LRPC，所以 E 错。")}
</div>

<div class="page">
{H3("9.3 Lesson 5.1 Extra Practice", "5.1 额外练习")} {AK}
{Q(1, "What does the Phillips curve illustrate in the context of macroeconomics?", "在宏观经济学中，菲利普斯曲线说明了什么？",
   [("The relationship between inflation and unemployment", "通胀与失业的关系"), ("The relationship between government spending and economic growth", "政府支出与经济增长的关系"), ("The impact of changes in interest rates on exchange rates", "利率变化对汇率的影响"), ("The connection between savings and investment", "储蓄与投资的联系"), ("The correlation between income inequality and poverty", "收入不平等与贫困的相关性")],
   "A", "By definition the Phillips curve relates inflation and unemployment. C is the FX market; D is loanable funds.", "按定义，菲利普斯曲线描述通胀与失业的关系。C 是外汇市场的内容；D 是可贷资金市场的内容。")}
{Q(2, "What might cause a shift in the Phillips curve in the long run?", "什么可能导致长期菲利普斯曲线移动？",
   [("Changes in consumer spending habits", "消费习惯变化"), ("Fluctuations in the stock market", "股市波动"), ("Shifts in government regulations", "政府监管变化"), ("Variations in international trade policies", "国际贸易政策变化"), ("Decrease in the time it takes for people to find jobs", "人们找工作所需时间减少")],
   "E", "Faster job finding lowers frictional unemployment → NRU↓ → LRPC shifts left. A, B and D affect AD (movements along SRPC). C is too vague to change the NRU.",
   "找工作更快 → 摩擦性失业下降 → NRU↓ → LRPC 左移。A、B、D 影响 AD（沿 SRPC 移动）。C 过于笼统，不一定改变 NRU。")}
{Q(3, "What is the primary distinction between a movement along the Phillips curve and a shift of the curve?", "沿菲利普斯曲线移动与曲线平移的主要区别是什么？",
   [("A movement results from changes in aggregate supply, while a shift is caused by changes in aggregate demand.", "移动由 AS 引起，平移由 AD 引起"), ("A movement results from changes in aggregate demand, while a shift is caused by changes in aggregate supply.", "移动由 AD 引起，平移由 AS 引起"), ("A movement reflects long-run adjustments, while a shift indicates short-run changes.", "移动反映长期调整，平移反映短期变化"), ("A movement is influenced by fiscal policy, while a shift is driven by monetary policy.", "移动受财政政策影响，平移由货币政策驱动"), ("A movement occurs due to changes in the NRU, while a shift is influenced by the money supply.", "移动由 NRU 变化引起，平移受货币供给影响")],
   "B", "This is the key rule of the lesson: AD → movement along SRPC; AS → shift of SRPC. A reverses it; D is wrong because both fiscal and monetary policy work through AD.",
   "这是本课的核心规则：AD → 沿 SRPC 移动；AS → SRPC 平移。A 说反了；D 错，因为财政和货币政策都通过 AD 起作用。")}
{Q(4, "If there is an increase in aggregate demand in the short run, what is the likely effect on the Phillips curve?", "如果短期内总需求增加，对菲利普斯曲线可能有什么影响？",
   [("A movement along the SRPC with higher inflation and lower unemployment", "沿 SRPC 移动，通胀更高、失业更低"), ("A movement along the SRPC with lower inflation and higher unemployment", "沿 SRPC 移动，通胀更低、失业更高"), ("A shift of the SRPC to the right with higher inflation and lower unemployment", "SRPC 右移，通胀更高、失业更低"), ("A shift of the SRPC to the left with lower inflation and higher unemployment", "SRPC 左移，通胀更低、失业更高"), ("A movement up the long-run Phillips curve", "沿 LRPC 向上移动")],
   "A", "AD↑ → move up/left along SRPC. B is the effect of AD↓. C and D wrongly say the curve shifts. E: the economy moves along SRPC, not LRPC, in the short run.",
   "AD↑ → 沿 SRPC 向左上移动。B 是 AD↓ 的结果。C、D 错在说曲线平移。E：短期是沿 SRPC 移动，不是沿 LRPC。")}
{Q(5, "Which of the following would cause a movement along the short-run Phillips curve? I. An increase in real wealth　II. A contractionary fiscal policy　III. A contractionary monetary policy", "下列哪些会造成沿 SRPC 的移动？I. 实际财富增加　II. 紧缩性财政政策　III. 紧缩性货币政策",
   [("I only", "仅 I"), ("II only", "仅 II"), ("II and III only", "仅 II 和 III"), ("I and II only", "仅 I 和 II"), ("I, II, III", "I、II、III")],
   "E (I, II, III)", "All three are AD shifters (wealth = W in P.E.W.S; fiscal and monetary policy = P), so all cause movements along SRPC.",
   "三项都是 AD 的移动因素（财富 = P.E.W.S 中的 W；财政和货币政策 = P），所以都会造成沿 SRPC 的移动。")}
{Q(6, "How does a positive supply shock affect the short-run Phillips curve?", "正向供给冲击如何影响 SRPC？",
   [("A movement along the curve with higher inflation and lower unemployment", "沿曲线移动，通胀更高、失业更低"), ("A movement along the curve with lower inflation and higher unemployment", "沿曲线移动，通胀更低、失业更高"), ("A shift to the left with lower inflation and higher unemployment", "左移，通胀更低、失业更高"), ("A shift to the left with lower inflation and lower unemployment", "左移，通胀更低、失业更低"), ("It leads to no change in the long-run Phillips curve", "LRPC 不变")],
   "D", "A positive supply shock raises SRAS → PL↓ and output↑ → lower inflation and lower unemployment together → SRPC shifts left. C gets the unemployment direction wrong; A and B wrongly call it a movement along the curve.",
   "正向供给冲击使 SRAS 增加 → 价格↓、产出↑ → 通胀和失业同时下降 → SRPC 左移。C 的失业方向错了；A 和 B 错把它当成沿曲线移动。")}
{Q(7, "Which of the following would cause a shift of the short-run Phillips curve? I. A small size of stock　II. A decrease in nominal wages　III. An increase in labor productivity", "下列哪些会使 SRPC 平移？I. 股市规模小　II. 名义工资下降　III. 劳动生产率提高",
   [("I only", "仅 I"), ("II only", "仅 II"), ("II and III only", "仅 II 和 III"), ("I and II only", "仅 I 和 II"), ("I, II, III", "I、II、III")],
   "C (II and III only)", "Nominal wages (input price) and productivity (technology) are SRAS factors → SRPC shifts. Size of stock is an AD factor → movement along SRPC only.",
   "名义工资（投入品价格）和生产率（技术）是 SRAS 因素 → SRPC 平移。股市规模是 AD 因素 → 只沿 SRPC 移动。")}
{Q(8, "What would happen to the Phillips curve if there is an increase in the natural rate of unemployment?", "如果自然失业率上升，菲利普斯曲线会怎样？",
   [("A movement along the curve with higher inflation and lower unemployment", "沿曲线移动，通胀更高、失业更低"), ("A movement along the curve with lower inflation and higher unemployment", "沿曲线移动，通胀更低、失业更高"), ("A shift to the left with lower inflation and higher unemployment", "左移，通胀更低、失业更高"), ("A shift to the right with higher inflation and lower unemployment", "右移，通胀更高、失业更低"), ("It leads to a rightward shift of the long-run Phillips curve", "LRPC 右移")],
   "E", "The LRPC sits at the NRU, so a higher NRU moves the LRPC to the right.", "LRPC 就位于 NRU 处，所以 NRU 上升 → LRPC 右移。")}
{Q(9, "In a limited-reserves market, what effect would a purchase of bonds have on the short-run Phillips curve?", "在有限准备金体系下，央行买入债券对 SRPC 有什么影响？",
   [("A movement along the curve with higher inflation and lower unemployment", "沿曲线移动，通胀更高、失业更低"), ("A movement along the curve with lower inflation and higher unemployment", "沿曲线移动，通胀更低、失业更高"), ("A shift to the left with lower inflation and higher unemployment", "左移，通胀更低、失业更高"), ("A shift to the right with higher inflation and lower unemployment", "右移，通胀更高、失业更低"), ("It leads to no change in the long-run Phillips curve", "LRPC 不变")],
   "A", "Buying bonds → MS↑ → interest rates↓ → I↑ → AD↑ → move up/left along SRPC. (E is also a true statement, but the question asks about the SRPC effect.)",
   "买债券 → 货币供给↑ → 利率↓ → 投资↑ → AD↑ → 沿 SRPC 向左上移动。（E 本身也是对的，但题目问的是对 SRPC 的影响。）")}
</div>

<div class="page">
{H3("9.4 Lesson 4.2 BOP Worksheet — Multiple Choice", "4.2 国际收支练习选择题")} {AK}
{Q(1, "Which of the following would be a current account transaction?", "下列哪项属于经常账户交易？",
   [("India buys $10 billion of new United States Treasury bonds.", "印度买 100 亿美元新发美国国债"), ("A United States firm buys 5 percent of the stock of another United States firm.", "一家美国公司买另一家美国公司 5% 的股票"), ("A United States firm builds a new factory in Kenya.", "美国公司在肯尼亚建新工厂"), ("A United States firm sells $500 million of its products to a Chinese company.", "美国公司向中国公司出售 5 亿美元产品"), ("The United States buys $8 billion worth of euros.", "美国买入 80 亿美元的欧元")],
   "D", "Selling products abroad = export = current account. A, C, E are asset/currency purchases → CFA. B is purely domestic and not in the BOP.",
   "向国外卖产品 = 出口 = 经常账户。A、C、E 是买资产或货币 → CFA。B 是纯国内交易，不计入国际收支。")}
{Q(2, "If a country has a current account deficit, which of the following must be true?", "如果一国经常账户逆差，下列哪项一定为真？",
   [("It must also show a deficit in its capital account.", "资本账户也一定逆差"), ("It must show a surplus in its capital account.", "资本账户一定顺差"), ("It must increase the purchases of foreign goods and services.", "必须增加购买外国商品服务"), ("It must increase the domestic interest rates on its bonds.", "必须提高国内债券利率"), ("It must limit the flow of foreign capital investment.", "必须限制外国资本流入")],
   "B", "CA + CFA = 0, so a CA deficit is always matched by a CFA (capital) surplus. The others are not required.", "CA + CFA = 0，所以经常账户逆差一定对应资本账户顺差。其他都不是必然的。")}
{Q(3, "Which of the following is an example of foreign direct investment?", "下列哪项是外国直接投资的例子？",
   [("A U.S. automobile manufacturer building a steel plant in Russia", "美国汽车制造商在俄罗斯建钢厂"), ("A U.S. citizen purchasing corporate bonds issued by a French firm", "美国公民买法国公司债券"), ("A Mexican citizen purchasing U.S. Treasury bills", "墨西哥公民买美国国库券"), ("The Federal Reserve purchasing Japanese yen", "美联储买入日元"), ("None of the above", "以上都不是")],
   "A", "FDI = building or buying real productive facilities abroad (factories, companies). B and C are financial (portfolio) investments; D is an FX transaction.",
   "FDI = 在国外建设或购买实际生产设施（工厂、公司）。B 和 C 是金融（证券）投资；D 是外汇交易。")}
{Q(4, "A country can have an increased surplus in its balance of trade as a result of", "一国贸易顺差增加可能是因为：",
   [("an increase in domestic inflation", "国内通胀上升"), ("declining imports and rising exports", "进口下降、出口上升"), ("higher tariffs imposed by its trading partners", "贸易伙伴提高关税"), ("an increase in financial capital inflow", "金融资本流入增加"), ("an increase in foreign direct investment", "外国直接投资增加")],
   "B", "Trade balance = exports − imports, so more exports and fewer imports raise the surplus. A makes our goods dearer (exports↓). C hurts our exports. D and E are CFA items (and tend to appreciate the currency, lowering NX).",
   "贸易差额 = 出口 − 进口，所以出口增加、进口减少会扩大顺差。A 使本国商品变贵（出口↓）。C 打击本国出口。D 和 E 是 CFA 项目（还会使本币升值、降低净出口）。")}
{Q(5, "When payments for exports flow into a country, how are those payments reported in the balance of payments?", "出口货款流入一国时，在国际收支中如何记录？",
   [("As a credit to the capital and financial account", "记为资本与金融账户贷方"), ("As a credit to the current account", "记为经常账户贷方"), ("As a credit to the current account (duplicate option on the sheet)", "记为经常账户贷方（原卷重复选项）"), ("As a debit from the current account", "记为经常账户借方"), ("As a debit from the trade balance", "记为贸易差额借方")],
   "B / C (a credit to the current account)", "Exports are goods and services (CA), and money flows in (credit). The original sheet repeats this option as B and C.",
   "出口属于商品和服务（CA），钱流入（贷方）。原卷 B、C 两项内容重复。")}

{H3("9.5 Lesson 4.3 ForEx MCQ", "4.3 外汇市场选择题")} {AK}
{Q(1, "In the foreign exchange market, the exchange rate is defined as", "在外汇市场中，汇率的定义是：",
   [("the quantity of a good to be traded for a unit of another good", "一单位商品可交换的另一种商品数量"), ("the price of one currency in terms of another currency", "一种货币用另一种货币表示的价格"), ("the price of goods around the world", "世界各地商品的价格"), ("the price of a good in terms of another good", "一种商品用另一种商品表示的价格"), ("the discount companies take when goods are returned", "退货时企业给的折扣")],
   "B", "Definition. A and D describe barter/relative prices of goods, not currencies.", "这是定义。A 和 D 描述的是商品之间的相对价格（物物交换），不是货币。")}
{Q(2, "Which best explains the change in the international value of the peso caused by a shift of the demand curve from D0 to D1 (leftward) in the dollar-peso FX market?", "在美元-比索外汇市场中，需求曲线从 D0 移到 D1（左移），哪项最能解释比索国际价值的变化？",
   [("The peso appreciated because Americans' demand for Mexican financial assets increased.", "比索升值，因为美国人对墨西哥金融资产的需求增加"), ("The peso appreciated because Mexicans' demand for U.S. financial assets increased.", "比索升值，因为墨西哥人对美国金融资产的需求增加"), ("The peso depreciated because Americans' demand for Mexican goods and services decreased.", "比索贬值，因为美国人对墨西哥商品服务的需求减少"), ("The peso depreciated because Mexicans' demand for American goods and services decreased.", "比索贬值，因为墨西哥人对美国商品服务的需求减少"), ("The peso depreciated because Americans are unwilling to sell products to Mexico.", "比索贬值，因为美国人不愿向墨西哥卖产品")],
   "C", "Demand for pesos comes from foreigners (Americans) who want Mexican goods or assets. Less American demand for Mexican goods → demand for pesos shifts left → peso depreciates. D would change the supply of pesos, not the demand. A and B say appreciate, but a leftward demand shift lowers the value.",
   "比索需求来自想买墨西哥商品或资产的外国人（美国人）。美国人对墨西哥商品需求减少 → 比索需求左移 → 比索贬值。D 改变的是比索供给而不是需求。A、B 说升值，但需求左移会使价值下降。")}
{Q(3, "If a French firm buys computers from the United States, there would be an increase in which of the following in the FX market?", "如果一家法国公司从美国买电脑，外汇市场上哪项会增加？",
   [("Demand for U.S. dollars and supply of euros", "美元需求和欧元供给"), ("Demand for both U.S. dollars and euros", "美元和欧元的需求"), ("Supply of U.S. dollars and demand for euros", "美元供给和欧元需求"), ("Supply of both U.S. dollars and euros", "美元和欧元的供给"), ("International value of the euro relative to the dollar", "欧元相对美元的国际价值")],
   "A", "Q1: the French firm needs dollars → demand for $↑. Q2: it pays with euros → supply of euros↑. The euro therefore depreciates, so E is wrong.", "问题 1：法国公司需要美元 → 美元需求↑。问题 2：它用欧元去换 → 欧元供给↑。因此欧元贬值，E 错。")}
{Q(4, "Which of the following would cause the U.S. dollar to increase in value compared to the Japanese yen?", "下列哪项会使美元相对日元升值？",
   [("An increase in the money supply in the U.S.", "美国货币供给增加"), ("The U.S. purchase of bonds on the open market", "美国在公开市场买入债券"), ("A contractionary fiscal policy", "紧缩性财政政策"), ("An increase in the interest rates in the U.S.", "美国利率上升"), ("An increase in the desire for Japanese goods and services", "对日本商品服务的需求增加")],
   "D", "Higher U.S. rates attract foreign capital → demand for $↑ → dollar appreciates. A and B lower U.S. rates (depreciate). C lowers government borrowing and rates (depreciate). E raises the supply of dollars to buy yen (depreciate).",
   "美国利率更高 → 吸引外国资本 → 美元需求↑ → 美元升值。A、B 使美国利率下降（贬值）。C 减少政府借款、降低利率（贬值）。E 使人们拿美元换日元，美元供给增加（贬值）。")}
{Q(5, "The U.S. government is running a budget deficit. What will most likely happen to the U.S. dollar in the FX market?", "美国政府出现预算赤字，美元在外汇市场最可能怎样？",
   [("Appreciate because interest rates will increase.", "升值，因为利率会上升"), ("Depreciate because interest rates will decrease.", "贬值，因为利率会下降"), ("Appreciate because interest rates will decrease.", "升值，因为利率会下降"), ("Depreciate because interest rates will increase.", "贬值，因为利率会上升"), ("Not change because the deficit has no effect on the exchange rate.", "不变，因为赤字不影响汇率")],
   "A", "A deficit means government borrowing → demand for loanable funds↑ → real interest rate↑ → foreign capital flows in → demand for $↑ → dollar appreciates. C and D pair the right direction with the wrong reason.",
   "赤字意味着政府借款 → 可贷资金需求↑ → 实际利率↑ → 外国资本流入 → 美元需求↑ → 美元升值。C、D 的方向和理由搭配错误。")}
{Q(6, "A depreciation of the U.S. dollar in FX markets will result in which of the following?", "美元在外汇市场贬值会导致什么？",
   [("A decrease in AD because net exports will increase.", "AD 下降，因为净出口增加"), ("A decrease in AD because imports will decrease.", "AD 下降，因为进口减少"), ("A decrease in AD because exports will increase.", "AD 下降，因为出口增加"), ("An increase in AD because imports will decrease.", "AD 上升，因为进口减少"), ("An increase in AD because exports will decrease.", "AD 上升，因为出口减少")],
   "D", "A cheaper dollar makes imports more expensive for Americans (imports↓) and U.S. exports cheaper (exports↑) → NX↑ → AD↑. A–C have AD falling; E has exports falling.",
   "美元贬值 → 美国人买进口品更贵（进口↓），美国出口更便宜（出口↑）→ 净出口↑ → AD↑。A–C 说 AD 下降；E 说出口下降，都错。")}
{Q(7, "Which of the following is likely to result in an inflow of financial capital to Country R?", "下列哪项可能导致金融资本流入 R 国？",
   [("An increase in administered interest rates by the central bank of Country R", "R 国央行提高管理利率"), ("A decrease in Country R's government budget deficit", "R 国政府预算赤字减少"), ("An increase in personal income tax rates in Country R", "R 国提高个人所得税率"), ("An increase in Country R's trade surplus", "R 国贸易顺差增加"), ("Increased political instability in Country R", "R 国政治不稳定加剧")],
   "A", "Higher interest rates mean higher returns on R's assets → foreign investors buy them → capital inflow. B lowers rates (less borrowing). C has no direct effect on returns. D is a CA change (and a CA surplus goes with a CFA deficit). E scares capital away.",
   "利率更高 → R 国资产回报更高 → 外国投资者买入 → 资本流入。B 使利率下降（借款减少）。C 不直接影响回报。D 是经常账户变化（CA 顺差对应 CFA 逆差）。E 会把资本吓跑。")}
{Q(8, "Mexico has limited reserves. If the central bank of Mexico increases its money supply, how will Mexico's inflation rate, the international value of the peso and the short-run unemployment rate change?", "墨西哥是有限准备金体系。如果墨西哥央行增加货币供给，墨西哥通胀率、比索国际价值和短期失业率怎样变化？", None,
   "b — Increase, Depreciate, Decrease", "MS↑ → interest rates↓ → I↑ → AD↑ → inflation↑ and unemployment↓; lower Mexican rates → capital leaves → supply of pesos↑ → peso depreciates.",
   "货币供给↑ → 利率↓ → 投资↑ → AD↑ → 通胀↑、失业↓；墨西哥利率下降 → 资本流出 → 比索供给↑ → 比索贬值。",
   T3(["", "Inflation 通胀", "Peso 比索", "SR unemployment 短期失业"], [["a", "Increase", "Appreciate", "Decrease"], ["<b>b</b>", "<b>Increase</b>", "<b>Depreciate</b>", "<b>Decrease</b>"], ["c", "Increase", "No change", "No change"], ["d", "Decrease", "Appreciate", "Increase"], ["e", "Decrease", "Depreciate", "Decrease"]]))}
{BOX(B("<b>Note on #8</b>: the answer key marks b, but in the key's copy row b reads “Increase / Depreciate / <u>Increase</u>”, while the student sheet reads “Increase / Depreciate / <u>Decrease</u>”. Expansionary policy raises AD, so short-run unemployment must <b>decrease</b>. The correct combination is <b>inflation↑, peso depreciates, unemployment↓</b>.",
       "<b>第 8 题说明</b>：答案卷标的是 b，但答案卷里 b 行写成了“上升 / 贬值 / <u>上升</u>”，学生卷是“上升 / 贬值 / <u>下降</u>”。扩张性政策使 AD 上升，短期失业一定<b>下降</b>。正确组合是<b>通胀↑、比索贬值、失业↓</b>。"), "warn")}
</div>

<div class="page">
{H3("9.6 Lesson 5.4 Worksheet (whole-unit review)", "5.4 练习（全单元复习）")} {AK}
{Q(1, "An increase in which of the following will lead to lower inflation and lower unemployment?", "下列哪项增加会同时降低通胀和失业？",
   [("Exports", "出口"), ("Aggregate demand", "总需求"), ("Labor productivity", "劳动生产率"), ("Government spending", "政府支出"), ("The international value of domestic currency", "本币的国际价值")],
   "C", "Lower inflation AND lower unemployment together = SRPC shifts left = SRAS increases. Higher productivity raises SRAS. A, B, D raise AD (inflation↑, unemployment↓). E (appreciation) lowers NX and AD (inflation↓ but unemployment↑).",
   "通胀和失业同时下降 = SRPC 左移 = SRAS 增加。生产率提高使 SRAS 增加。A、B、D 使 AD 上升（通胀↑、失业↓）。E（本币升值）使净出口和 AD 下降（通胀↓但失业↑）。")}
{Q(2, "Which of the following could cause a rightward shift of the long-run Phillips curve?", "下列哪项可能使 LRPC 右移？",
   [("An increase in manufacturing automation", "制造业自动化程度提高"), ("New job-training programs", "新的职业培训计划"), ("A decline in the labor force participation rate", "劳动参与率下降"), ("A prolonged economic expansion", "长期的经济扩张"), ("A decrease in immigration", "移民减少")],
   "A", "Automation makes some workers' skills obsolete → structural unemployment↑ → NRU↑ → LRPC shifts right. B lowers the NRU (shifts left). D is an AD/business-cycle effect. C and E change the size of the labor force, not the natural rate.",
   "自动化使部分工人的技能过时 → 结构性失业↑ → NRU↑ → LRPC 右移。B 降低 NRU（左移）。D 是 AD/经济周期的影响。C 和 E 改变的是劳动力规模，而不是自然失业率。")}
{Q(3, "Which of the following would be a current account transaction?", "下列哪项属于经常账户交易？",
   [("India buys $10 billion of new U.S. Treasury bonds.", "印度买 100 亿美元美国国债"), ("A U.S. firm buys 5 percent of the stock of another U.S. firm.", "美国公司买另一家美国公司 5% 股票"), ("A U.S. firm builds a new factory in Kenya.", "美国公司在肯尼亚建厂"), ("A U.S. firm sells $500 million of its products to a British company.", "美国公司向英国公司出售 5 亿美元产品"), ("The U.S. buys $8 billion worth of euros.", "美国买入 80 亿美元欧元")],
   "D", "An export of goods = current account. A, C and E are asset or currency transactions (CFA); B is domestic.", "商品出口 = 经常账户。A、C、E 是资产或货币交易（CFA）；B 是国内交易。")}
{Q(4, "If a country has a current account deficit, which of the following must be true?", "如果一国经常账户逆差，下列哪项一定为真？",
   [("It must also show a deficit in its capital account.", "资本账户也逆差"), ("It must show a surplus in its capital account.", "资本账户一定顺差"), ("It must increase purchases of foreign goods and services.", "必须增加购买外国商品服务"), ("It must increase domestic interest rates on its bonds.", "必须提高国内债券利率"), ("None of the above is true.", "以上都不对")],
   "B", "CA + CFA = 0.", "CA + CFA = 0，经常账户逆差必然对应资本账户顺差。")}
{Q(5, "Assume an increase in U.S. consumers' preference for Japanese automobiles. Which change will most likely take place in the market for dollars?", "假设美国消费者更偏好日本汽车，美元市场最可能发生什么变化？",
   [("It will take more yen to purchase the same amount of dollars.", "买同样多的美元需要更多日元"), ("Both the demand for and the supply of dollars will decrease.", "美元的需求和供给都减少"), ("There will be no change in the FX market.", "外汇市场没有变化"), ("The demand for dollars will increase.", "美元需求增加"), ("The supply of dollars will increase.", "美元供给增加")],
   "E", "Americans need yen to buy Japanese cars, so they supply dollars → supply of $↑ → the dollar depreciates, which means it takes <b>fewer</b> yen to buy a dollar (A is wrong). Demand for dollars comes from foreigners and does not change (D wrong).",
   "美国人要用日元买日本车，于是拿美元去换 → 美元供给↑ → 美元贬值，也就是买 1 美元需要的日元<b>更少</b>（A 错）。美元需求来自外国人，这里没有变化（D 错）。")}
{Q(6, "If real interest rates in the U.S. fall relative to real interest rates in Great Britain, which of the following will occur?", "如果美国实际利率相对英国下降，会发生什么？",
   [("British investors will buy more U.S. securities.", "英国投资者会买更多美国证券"), ("British exports to the U.S. will increase.", "英国对美出口增加"), ("The supply of dollars will decrease.", "美元供给减少"), ("U.S. investors' demand for British pounds will decrease.", "美国投资者对英镑的需求减少"), ("The British pound will appreciate relative to the dollar.", "英镑相对美元升值")],
   "E", "British assets now pay more → investors (both U.S. and British) move money into Britain → demand for pounds↑ and supply of dollars↑ → the pound appreciates. A, C and D all describe the opposite. B: a stronger pound makes British exports dearer, so they fall.",
   "英国资产回报相对更高 → 投资者（美国人和英国人）把钱转到英国 → 英镑需求↑、美元供给↑ → 英镑升值。A、C、D 都说反了。B：英镑走强使英国出口更贵，出口反而下降。")}
{Q(7, "Economic growth is best defined as", "经济增长最准确的定义是：",
   [("a reduction in the infant mortality rate", "婴儿死亡率下降"), ("a decrease in the unemployment rate", "失业率下降"), ("a sustained increase in real GDP per capita", "人均实际 GDP 的持续增长"), ("a short-run increase in GDP without inflation", "无通胀的短期 GDP 增长"), ("an increase in the labor force participation rate", "劳动参与率提高")],
   "C", "Growth means the economy's capacity rises over time per person — a sustained increase in real GDP per capita (LRAS shifts right). A, B, E are not output measures; D is only short run.",
   "经济增长是指人均产出能力长期上升——人均实际 GDP 的持续增长（LRAS 右移）。A、B、E 不是产出指标；D 只是短期。")}
{Q(8, "Assuming a banking system with limited reserves, a decrease in the money supply will result in a decrease in", "在有限准备金体系下，货币供给减少会导致下列哪项下降？",
   [("output in the short run and in the long run", "短期和长期产出"), ("the price level (or inflation rate) in the short run and no change in output in the long run", "短期价格水平（通胀率）下降，长期产出不变"), ("the price level in the short run and a decrease in output in the long run", "短期价格下降，长期产出下降"), ("output in the long run but not in the short run", "长期产出下降，短期不变"), ("output in the long run and no change in the price level in the short run", "长期产出下降，短期价格不变")],
   "B", "Monetary neutrality: MS↓ lowers AD, so the price level falls in the short run (output also dips), but in the long run output returns to YF. A, C, D, E all claim a long-run output change, which neutrality rules out.",
   "货币中性：货币供给↓ 使 AD 下降，短期价格水平下降（产出也暂时下降），但长期产出回到 YF。A、C、D、E 都说长期产出改变，与货币中性矛盾。")}
</div>
"""

# ======================== 10. FRQs ========================
S9 = f"""
<div class="page">
{H2("FRQs with Model Answers", "简答题与参考答案", "10 ·")}
{H3("10.1 Lesson 5.1 FRQ #1 — Country X above full employment", "5.1 FRQ #1：X 国产出高于充分就业")} {MY}
{B("<b>Prompt</b>: Assume the economy of Country X is operating above its full-employment output level.", "<b>题目</b>：假设 X 国经济运行在充分就业产出水平之上。")}
{BL([
 ("<b>(a)</b> Draw AD, SRAS and LRAS; show the short-run equilibrium (PLe, Ye). → AD and SRAS cross to the <b>right</b> of LRAS, so Ye &gt; YF.", "<b>(a)</b> 画 AD、SRAS、LRAS，标出短期均衡（PLe、Ye）。→ AD 与 SRAS 的交点在 LRAS <b>右侧</b>，Ye &gt; YF。"),
 ("<b>(b)</b> Draw SRPC and LRPC; label the point matching (a) as Z. → Z is on SRPC to the <b>left</b> of LRPC (unemployment below the NRU, higher inflation).", "<b>(b)</b> 画 SRPC 和 LRPC，把对应 (a) 的点标为 Z。→ Z 在 SRPC 上、LRPC <b>左侧</b>（失业低于 NRU，通胀较高）。"),
 ("<b>(c)</b> The central bank wants full employment and the banking system has ample reserves. What should it do? → <b>Raise the administered interest rate</b> (e.g., interest on reserve balances) — contractionary policy to close the inflationary gap.", "<b>(c)</b> 央行希望回到充分就业，银行体系为充足准备金。该怎么做？→ <b>提高管理利率</b>（如准备金余额利率）——用紧缩政策消除通胀缺口。"),
 ("<b>(d)(i)</b> Effect on the nominal interest rate: <b>increases</b>.", "<b>(d)(i)</b> 对名义利率的影响：<b>上升</b>。"),
 ("<b>(d)(ii)</b> Effect on employment, explained: <b>employment decreases</b> — higher interest rates make borrowing more expensive → investment and interest-sensitive consumption fall → AD shifts left → real output falls → firms need fewer workers.", "<b>(d)(ii)</b> 对就业的影响并解释：<b>就业下降</b>——利率上升使借贷更贵 → 投资和对利率敏感的消费减少 → AD 左移 → 实际产出下降 → 企业需要的工人减少。"),
])}
{FIG([(g_inflation(), "(a) Ye &gt; YF (inflationary gap).", "(a) Ye &gt; YF（通胀缺口）。"), (g_pc_point_z(), "(b) Point Z left of LRPC.", "(b) Z 点在 LRPC 左侧。")])}

{H3("10.2 Lesson 4.3 ForEx FRQ — Sweden and the UK", "4.3 外汇 FRQ：瑞典与英国")} {AK}
{BL([
 ("<b>(a)</b> Sweden is in long-run equilibrium: draw AD, SRAS and LRAS crossing at one point; label Y1 and PL1.", "<b>(a)</b> 瑞典处于长期均衡：画 AD、SRAS、LRAS 交于一点，标 Y1、PL1。"),
 ("<b>(b)</b> The UK decreases its imports from Sweden → Swedish exports fall → <b>AD shifts left</b>; Y2 &lt; Y1 and PL2 &lt; PL1.", "<b>(b)</b> 英国减少从瑞典的进口 → 瑞典出口下降 → <b>AD 左移</b>；Y2 &lt; Y1，PL2 &lt; PL1。"),
 ("<b>(c)</b> Cyclical unemployment or inflation? → <b>Cyclical unemployment</b>: lower exports pushed real output below full employment, so unemployment rose above the natural rate.", "<b>(c)</b> 更担心周期性失业还是通胀？→ <b>周期性失业</b>：出口下降使实际产出低于充分就业，失业率高于自然失业率。"),
 ("<b>(d)</b> Limited reserves; return to long-run equilibrium → <b>buy bonds</b>: MS↑ → interest rates↓ → spending↑ → AD shifts back right.", "<b>(d)</b> 有限准备金，要回到长期均衡 → <b>买入债券</b>：货币供给↑ → 利率↓ → 支出↑ → AD 回到右边。"),
 ("<b>(e)</b> Krona FX graph: the UK buys fewer Swedish goods → <b>demand for krona decreases</b> → the krona <b>depreciates</b>.", "<b>(e)</b> 克朗外汇图：英国少买瑞典商品 → <b>克朗需求下降</b> → 克朗<b>贬值</b>。"),
 ("<b>(f)</b> To reverse the exchange-rate change with interest rates → <b>sell bonds</b>.", "<b>(f)</b> 要通过利率把汇率变化逆转回来 → <b>卖出债券</b>。"),
 ("<b>(g)</b> Explain: selling bonds → MS↓ → Swedish interest rates↑ → financial capital flows into Sweden → demand for krona↑ → <b>the krona appreciates</b>.", "<b>(g)</b> 解释：卖债券 → 货币供给↓ → 瑞典利率↑ → 金融资本流入瑞典 → 克朗需求↑ → <b>克朗升值</b>。"),
])}
{FIG([(g_recession(), "(b) AD shifts left: recessionary gap.", "(b) AD 左移：衰退缺口。"), (g_fx("£/Krona", "Q of Krona", "D-", "D krona1", "S krona", "", "D krona2"), "(e) Demand for krona falls → krona depreciates.", "(e) 克朗需求下降 → 克朗贬值。")])}
{BOX(B("<b>Key insight</b>: (d) says buy bonds but (f) says sell bonds. Fixing output and fixing the exchange rate call for opposite policies — the two goals conflict. This policy-conflict idea is a favourite FRQ twist.",
       "<b>关键点</b>：(d) 要买债券，(f) 却要卖债券。恢复产出和恢复汇率需要相反的政策，两个目标互相冲突。这种“政策目标冲突”是 FRQ 常见的考法。"), "warn")}
</div>

<div class="page">
{H3("10.3 Lesson 4.4 FRQ Practice (ForEx review, mandatory HW)", "4.4 FRQ 练习（外汇复习，必做作业）")} {MY}
{B("<b>Prompt</b>: The U.S. economy is in short-run equilibrium at an output level greater than potential output.", "<b>题目</b>：美国经济处于短期均衡，产出高于潜在产出。")}
{BL([
 ("<b>(a)</b> Draw AD, SRAS, LRAS; label Y1, PL1 and YF. → Y1 to the right of YF (inflationary gap).", "<b>(a)</b> 画 AD、SRAS、LRAS，标出 Y1、PL1、YF。→ Y1 在 YF 右侧（通胀缺口）。"),
 ("<b>(b)</b> Government spending increases by $100 billion → <b>AD shifts right</b>; Y2 &gt; Y1, PL2 &gt; PL1.", "<b>(b)</b> 政府支出增加 1000 亿美元 → <b>AD 右移</b>；Y2 &gt; Y1，PL2 &gt; PL1。"),
 ("<b>(c)</b> MPC = 0.8. Maximum change in real output: multiplier = 1/(1 − 0.8) = 5 → 5 × $100B = <b>$500 billion</b>.", "<b>(c)</b> MPC = 0.8，实际产出的最大变化：乘数 = 1/(1 − 0.8) = 5 → 5 × 1000 亿 = <b>5000 亿美元</b>。"),
 ("<b>(d)</b> Limited-reserves money market: higher real output raises the transactions demand for money → <b>MD shifts right</b> (MS vertical, unchanged) → <b>nominal interest rate rises</b>.", "<b>(d)</b> 有限准备金货币市场：实际产出增加 → 交易性货币需求增加 → <b>MD 右移</b>（MS 垂直不变）→ <b>名义利率上升</b>。"),
 ("<b>(e)</b> One monetary action to correct the disequilibrium in (b) (an inflationary gap): <b>sell bonds</b> on the open market (or raise the discount rate / reserve requirement).", "<b>(e)</b> 纠正 (b) 中失衡（通胀缺口）的一项货币政策：在公开市场<b>卖出债券</b>（或提高贴现率/准备金率）。"),
 ("<b>(f)(i)</b> Demand for dollars, explained: <b>increases</b> — the contractionary policy raises U.S. interest rates, so European investors want U.S. financial assets and need dollars to buy them.", "<b>(f)(i)</b> 美元需求并解释：<b>增加</b>——紧缩政策提高美国利率，欧洲投资者想买美国金融资产，需要美元。"),
 ("<b>(f)(ii)</b> International value of the dollar: <b>appreciates</b>.", "<b>(f)(ii)</b> 美元国际价值：<b>升值</b>。"),
 ("<b>(g)</b> The Fed wants to keep the dollar's value constant (offset the appreciation): <b>buy euros</b> and <b>sell dollars</b> — selling dollars raises their supply and pushes the value back down.", "<b>(g)</b> 美联储想保持美元价值不变（抵消升值）：<b>买入欧元</b>、<b>卖出美元</b>——卖美元增加美元供给，把美元价值压回去。"),
])}
{FIG([(g_ad_shift_right(), "(b) G↑ → AD shifts right.", "(b) 政府支出↑ → AD 右移。"), (g_money_md(), "(d) MD shifts right → nominal i rises.", "(d) 货币需求右移 → 名义利率上升。")])}

{H3("10.4 How to Write the Quest FRQ", "Quest FRQ 答题方法")}
{BL([
 ("<b>Graph</b>: label both axes, every curve, the original and new equilibrium values, and show the direction of the shift with an arrow.", "<b>画图</b>：两个坐标轴、每条曲线、原来和新的均衡值都要标清楚，用箭头表示移动方向。"),
 ("<b>Identify the gap</b>: Y &gt; YF = inflationary (U &lt; NRU); Y &lt; YF = recessionary (U &gt; NRU, worry about cyclical unemployment).", "<b>判断缺口</b>：Y &gt; YF = 通胀缺口（失业 &lt; NRU）；Y &lt; YF = 衰退缺口（失业 &gt; NRU，担心周期性失业）。"),
 ("<b>Choose the policy</b>: inflationary gap → contractionary (sell bonds / raise discount rate or reserve requirement / raise IORB; G↓ or taxes↑); recessionary gap → expansionary.", "<b>选择政策</b>：通胀缺口 → 紧缩（卖债券/提高贴现率或准备金率/提高 IORB；减少政府支出或加税）；衰退缺口 → 扩张。"),
 ("<b>Write the chain</b>: policy → interest rate → investment → AD → PL, Y, U; and interest rate → capital flows → currency demand/supply → appreciation/depreciation → NX → AD.", "<b>写出传导链</b>：政策 → 利率 → 投资 → AD → 价格、产出、失业；以及 利率 → 资本流动 → 货币供需 → 升值/贬值 → 净出口 → AD。"),
 ("<b>BOP</b>: capital inflow → CFA toward surplus; currency appreciates → NX↓ → CA toward deficit.", "<b>国际收支</b>：资本流入 → CFA 趋向顺差；本币升值 → 净出口↓ → CA 趋向逆差。"),
 ("For any “Explain” part, write the full cause-and-effect chain (“because… therefore…”) — a bare conclusion earns no point.", "凡是 “Explain” 的小问，一定要写完整的因果链（“因为……所以……”），只写结论拿不到分。"),
], ordered=True)}
</div>
"""

# ======================== 11. CHEAT SHEET ========================
S10 = f"""
<div class="page">
{H2("Cheat Sheet, Common Mistakes &amp; File List", "速记表、易错点与文件清单", "11 ·")}
{TABLE(["Event 事件", "AD-AS", "Phillips curve 菲利普斯曲线", "Currency 本币", "BOP 国际收支"], [
 ["AD↑ (G↑, T↓, NX↑, wealth↑, confidence↑)<br><span class='cn'>AD↑（支出↑、减税、净出口↑、财富↑、信心↑）</span>", "PL↑ Y↑", "Up/left along SRPC 沿 SRPC 左上", "—", "—"],
 ["AD↓ (G↓, T↑, wealth↓, confidence↓)<br><span class='cn'>AD↓（支出↓、加税、财富↓、信心↓）</span>", "PL↓ Y↓", "Down/right along SRPC 沿 SRPC 右下", "—", "—"],
 ["SRAS↓ (wages↑, oil↑, expected inflation↑, productivity↓)<br><span class='cn'>SRAS↓（工资↑、油价↑、预期通胀↑、生产率↓）</span>", "PL↑ Y↓ stagflation 滞胀", "SRPC shifts right 右移", "—", "—"],
 ["SRAS↑ (input prices↓, productivity↑, technology↑)<br><span class='cn'>SRAS↑（投入品价格↓、生产率↑、技术↑）</span>", "PL↓ Y↑", "SRPC shifts left 左移", "—", "—"],
 ["NRU↑ (longer job search, minimum wage↑, skills mismatch)<br><span class='cn'>NRU↑（找工作更久、最低工资↑、技能错配）</span>", "LRAS left 左移", "LRPC shifts right 右移", "—", "—"],
 ["NRU↓ (job training, better matching)<br><span class='cn'>NRU↓（职业培训、更好匹配）</span>", "LRAS right 右移", "LRPC shifts left 左移", "—", "—"],
 ["Expansionary monetary (buy bonds / lower IORB)<br><span class='cn'>扩张性货币政策（买债券/降 IORB）</span>", "r↓ I↑ AD↑", "Up/left along SRPC", "Depreciates 贬值", "CFA→deficit, CA→surplus"],
 ["Contractionary monetary (sell bonds / raise IORB)<br><span class='cn'>紧缩性货币政策（卖债券/升 IORB）</span>", "r↑ I↓ AD↓", "Down/right along SRPC", "Appreciates 升值", "CFA→surplus, CA→deficit"],
 ["Budget deficit↑ (more borrowing)<br><span class='cn'>预算赤字↑（借款增加）</span>", "r↑, crowding out 挤出", "—", "Appreciates 升值", "Capital inflow 资本流入"],
 ["Domestic income↑<br><span class='cn'>本国收入↑</span>", "—", "—", "Depreciates (imports↑) 贬值", "—"],
 ["Foreign demand for our goods↑<br><span class='cn'>外国对本国商品需求↑</span>", "NX↑ AD↑", "Up/left along SRPC", "Appreciates 升值", "CA credit"],
 ["Our currency appreciates<br><span class='cn'>本币升值</span>", "NX↓ AD↓", "Down/right along SRPC", "—", "CA→deficit"],
 ["Our currency depreciates<br><span class='cn'>本币贬值</span>", "NX↑ AD↑", "Up/left along SRPC", "—", "CA→surplus"],
 ["Foreign FDI into us↓<br><span class='cn'>外国对本国 FDI↓</span>", "—", "—", "Depreciates 贬值", "CFA↓, CA↑"],
])}
{BOX('<h4 style="margin-top:0">Mnemonics 口诀</h4>' + BL([
 ("AD shifters <b>P.E.W.S</b>: Policy · Expectations · Wealth · Size of stock", "AD 移动因素 <b>P.E.W.S</b>：政策 · 预期 · 财富 · 股市规模"),
 ("SRAS shifters <b>T.I.E</b>: Technology · Input prices · Expectations of inflation", "SRAS 移动因素 <b>T.I.E</b>：技术 · 投入品价格 · 通胀预期"),
 ("AD → <b>movement along</b> SRPC; SRAS → SRPC <b>shifts the opposite way</b>; NRU → <b>LRPC shifts</b>", "AD → <b>沿 SRPC 移动</b>；SRAS → SRPC <b>反方向平移</b>；NRU → <b>LRPC 平移</b>"),
 ("BOP: <b>CA + CFA = 0</b>; money in = credit, money out = debit", "国际收支：<b>CA + CFA = 0</b>；钱进 = 贷方，钱出 = 借方"),
 ("FX: whoever's stuff you want → <b>their currency's demand↑</b>; whatever you pay with → <b>that currency's supply↑</b>", "外汇：想要谁的东西 → <b>谁的货币需求↑</b>；拿什么去换 → <b>那种货币供给↑</b>"),
 ("<b>High interest rate → capital in → currency appreciates</b>", "<b>利率高 → 资本流入 → 货币升值</b>"),
 ("Appreciation → NX↓ → AD↓; depreciation → NX↑ → AD↑", "升值 → 净出口↓ → AD↓；贬值 → 净出口↑ → AD↑"),
 ("Monetary neutrality: in the long run money changes only the price level, not real GDP or unemployment", "货币中性：长期货币只改变价格水平，不改变实际 GDP 和失业"),
]), "key")}
{BOX('<h4 style="margin-top:0">Common Mistakes 易错点</h4>' + BL([
 ("An AD change does <b>not</b> shift SRPC or LRPC.", "AD 变化<b>不会</b>移动 SRPC 或 LRPC。"),
 ("Higher nominal wages: SRPC shifts right, LRPC unchanged.", "名义工资上升：SRPC 右移，LRPC 不变。"),
 ("LRPC depends only on the NRU (frictional + structural), never on cyclical unemployment.", "LRPC 只取决于 NRU（摩擦性 + 结构性），与周期性失业无关。"),
 ("“Size of stock” is an AD factor, not an SRAS factor.", "“股市规模”是 AD 因素，不是 SRAS 因素。"),
 ("Investment income (interest, dividends) is in the <b>CA</b>; buying stocks, bonds, factories is in the CFA.", "投资收入（利息、股息）属于<b>经常账户</b>；买卖股票、债券、工厂才属于 CFA。"),
 ("FDI into our country = CFA <b>credit</b>.", "外国对本国的 FDI = CFA <b>贷方</b>。"),
 ("FX axis: vertical = other currency per unit of this currency; horizontal = quantity of this currency.", "外汇图坐标：纵轴 = 每单位本币值多少外币；横轴 = 本币数量。"),
 ("Ample reserves → the tool is administered rates (IORB), <b>not</b> open-market operations.", "充足准备金 → 工具是管理利率（IORB），<b>不是</b>公开市场操作。"),
 ("To hold the exchange rate after an appreciation: sell our currency, buy foreign currency.", "本币升值后要维持汇率：卖出本币、买入外币。"),
 ("Domestic income↑ makes our currency depreciate (we buy more imports) — not appreciate.", "本国收入↑ 使本币贬值（进口增加），不是升值。"),
 ("The ForEx MCQ #8 answer key has a typo (see 9.5).", "ForEx MCQ 第 8 题答案卷有笔误（见 9.5）。"),
]), "warn")}
{H3("File List", "文件清单")}
{TABLE(["Lesson 课", "Files used 使用的文件"], [
 ["Study Guide", "JF Unit 5 Study Guide: The Long Road Ahead (schedule, targets, vocab 日程、目标、词汇)"],
 ["5.1 Phillips Curve", "Lecture slides · Note template · MCQ #1 + AK #1 · FRQ #1 · Extra Practice + AK"],
 ["4.2 Balance of Payments", "Lecture slides · Worksheet + AK"],
 ["4.3 Foreign Exchange", "Lecture slides · Note template · MCQ + AK · FRQ + AK · 4.4 FRQ Practice (ForEx review HW)"],
 ["5.4 Bigger Connections", "Lecture slides · Note-taker / Worksheet · Worksheet AK"],
 ["2008 Crisis", "2008 Financial Collapse doc · Slide deck"],
 ["Quest", "Prep for Quest"],
])}
<p class="small">Not included 未纳入：YouTube videos, the ReviewEcon FX game, the late-work form, and Review Day 1/2 + final-exam materials (Winter Final, not the Unit 5 Quest). Slide images have no text, so the graphs here are redrawn from the lesson content. YouTube 视频、ReviewEcon 外汇游戏、迟交表，以及 Review Day 1/2 和期末资料（属于期末考，不是 Unit 5 Quest）。课件图片没有文字，本 PDF 的图按课件内容重新绘制。</p>
</div>
"""
