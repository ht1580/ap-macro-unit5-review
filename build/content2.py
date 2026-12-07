from lib import *

# ======================== 3. BOP ========================
S2 = f"""
<div class="page">
{H2("Balance of Payments (Lesson 4.2 / 5.2)", "国际收支", "3 ·")}
{B("<b>LT:</b> I can define balance of payments, current account, and capital &amp; financial account. I can identify which items belong in these accounts and whether the account is in a surplus or deficit.",
   "<b>学习目标：</b>会定义国际收支、经常账户、资本与金融账户；能判断交易属于哪个账户，以及账户是顺差还是逆差。")}
{BOX(B("<b>Balance of Payments (BOP)</b> = a summary of a country's transactions with other countries. It has two accounts — the <b>Current Account (CA)</b> and the <b>Capital &amp; Financial Account (CFA)</b>. Goal: track the flow of <b>money</b>. Money flowing <b>in</b> = <b>credit (+)</b>; money flowing <b>out</b> = <b>debit (−)</b>.<br><span style='font-size:12pt'><b>CA + CFA = 0</b></span> → a CA deficit means a CFA surplus, and vice versa.",
       "<b>国际收支（BOP）</b>= 一个国家与其他国家所有交易的汇总，由<b>经常账户（CA）</b>和<b>资本与金融账户（CFA）</b>组成，目的是追踪<b>钱</b>的流向。钱流<b>入</b>本国 = <b>贷方（+）</b>；钱流<b>出</b> = <b>借方（−）</b>。<br><b>CA + CFA = 0</b> → 经常账户逆差就意味着资本与金融账户顺差，反之亦然。"), "key")}

{H3("3.1 Current Account (CA)", "经常账户")}
{BL([
 ("<b>Net exports</b> (goods and services): exports = credit, imports = debit. <b>Trade deficit</b>: exports &lt; imports; <b>trade surplus</b>: exports &gt; imports.", "<b>净出口</b>（商品和服务）：出口 = 贷方，进口 = 借方。<b>贸易逆差</b>：出口 &lt; 进口；<b>贸易顺差</b>：出口 &gt; 进口。"),
 ("<b>Investment income</b>: interest and dividends earned on assets owned abroad (credit) or paid to foreign owners of domestic assets (debit). <i>The income is in CA, even though buying the asset is in CFA.</i>", "<b>投资收入</b>：本国在海外资产上赚取的利息和股息（贷方），或付给外国人的利息和股息（借方）。<i>收入记在 CA，购买资产本身记在 CFA。</i>"),
 ("<b>Net unilateral transfers</b> = transfers received − transfers paid: foreign aid, pensions, remittances (immigrants sending money home = debit).", "<b>单方面转移净额</b> = 收到的转移 − 付出的转移：对外援助、养老金、侨汇（移民寄钱回家 = 借方）。"),
])}

{H3("3.2 Capital &amp; Financial Account (CFA)", "资本与金融账户")}
{BL([
 ("Records payments for <b>assets</b> and financial capital transfers.", "记录<b>资产</b>的买卖和金融资本的转移。"),
 ("<b>Financial investments</b>: stocks, bonds, CDs. Foreigners buying U.S. Treasury bonds = U.S. CFA credit.", "<b>金融投资</b>：股票、债券、存单。外国人买美国国债 = 美国 CFA 贷方。"),
 ("<b>Foreign direct investment (FDI)</b>: building a factory abroad or buying a foreign company (e.g., Toyota building a plant in the U.S.; a German company buying a U.S. company → U.S. CFA credit).", "<b>外国直接投资（FDI）</b>：在国外建厂或收购外国公司（如丰田在美国建厂、德国公司收购美国公司 → 美国 CFA 贷方）。"),
 ("<b>Foreign-exchange market transactions</b>: buying and selling one country's currency (e.g., a central bank buying euros).", "<b>外汇市场交易</b>：买卖一国货币（例如央行买入欧元）。"),
 ("<b>Capital inflow</b> (foreigners buy our assets) = CFA credit → surplus. <b>Capital outflow</b> (we buy foreign assets) = CFA debit → deficit.", "<b>资本流入</b>（外国人买本国资产）= CFA 贷方 → 顺差。<b>资本流出</b>（本国人买外国资产）= CFA 借方 → 逆差。"),
])}
{BOX(B("<b>Two-step method</b>: (1) Is the thing bought or sold a <b>good, service, income or gift</b> (→ CA) or an <b>asset</b> — stock, bond, factory, company, currency (→ CFA)? (2) Does money flow <b>into</b> our country (credit) or <b>out</b> (debit)? Whenever we <b>sell</b> something to foreigners (including an asset), money comes in = credit.",
       "<b>两步判断法</b>：(1) 买卖的是<b>商品、服务、收入或赠与</b>（→ CA），还是<b>资产</b>——股票、债券、工厂、公司、货币（→ CFA）？(2) 钱是流<b>入</b>本国（贷方）还是流<b>出</b>（借方）？只要本国把东西<b>卖</b>给外国人（包括卖资产），钱就流入 = 贷方。"))}
{BOX(B("<b>Why must CA + CFA = 0?</b> Every dollar a country pays to the rest of the world must come back either to buy its goods and services (CA) or its assets (CFA). If the U.S. imports more than it exports (CA deficit), foreigners are left holding dollars, which they use to buy U.S. assets (CFA surplus).",
       "<b>为什么 CA + CFA 一定等于 0？</b>一个国家付给外国的每一美元，最终都会回来：要么购买它的商品和服务（CA），要么购买它的资产（CFA）。如果美国进口大于出口（CA 逆差），外国人手里就多出美元，他们会用这些美元买美国资产（CFA 顺差）。"))}

{H3("3.3 BOP Worksheet Table (official answer key)", "BOP 练习表（官方答案）")} <span class="tag ak">AK</span>
{TABLE(["Transaction (U.S. view) 交易（美国视角）", "Account 账户", "Component 组成", "C/D", "Why 原因"], [
 ["Mexican consumers buy $10B in cars from Ford<br><span class='cn'>墨西哥消费者向福特买 100 亿美元汽车</span>", "CA", "Net Exports", "C", "U.S. export → money in<br><span class='cn'>美国出口，钱流入</span>"],
 ["Japanese investors purchase $50B in U.S. Treasury bonds<br><span class='cn'>日本投资者买 500 亿美元美国国债</span>", "CFA", "Financial Investments", "C", "Foreigners buy a U.S. asset<br><span class='cn'>外国人买美国资产</span>"],
 ["The U.S. sends $25B in disaster relief to Haiti<br><span class='cn'>美国向海地提供 250 亿美元救灾援助</span>", "CA", "Net Unilateral Transfers", "D", "Gift out<br><span class='cn'>无偿转出</span>"],
 ["Apple hires 250,000 workers in China to assemble iPhones<br><span class='cn'>苹果雇 25 万中国工人组装 iPhone</span>", "CA", "Net Exports", "D", "U.S. buys a service = import<br><span class='cn'>美国购买服务 = 进口</span>"],
 ["General Motors purchases Toyota<br><span class='cn'>通用汽车收购丰田</span>", "CFA", "Foreign Direct Investment", "D", "U.S. buys a foreign company<br><span class='cn'>美国买外国公司</span>"],
 ["Bank of America pays $10M interest to Swiss investors<br><span class='cn'>美国银行向瑞士投资者支付 1000 万美元利息</span>", "CA", "Investment Income", "D", "Income paid out<br><span class='cn'>收入流出</span>"],
 ["American investors purchase stocks in German auto companies<br><span class='cn'>美国投资者买德国汽车公司股票</span>", "CFA", "Financial Investments", "D", "U.S. buys a foreign asset<br><span class='cn'>美国买外国资产</span>"],
 ["Undocumented workers in the U.S. send wages home<br><span class='cn'>在美无证工人把工资寄回家</span>", "CA", "Net Unilateral Transfers", "D", "Remittance out<br><span class='cn'>侨汇流出</span>"],
])}

{H3("3.4 Worked Example: Econland (Quest Prep #7)", "计算例：Econland")}
{TABLE(["Transaction 交易", "Value", "Account", "±"], [
 ["Exports 出口", "$630", "CA", "+"], ["Imports 进口", "$700", "CA", "−"],
 ["Income Econland earns on its foreign investments 本国在海外投资赚的收入", "$50", "CA", "+"],
 ["Income paid to foreign investors 付给外国投资者的收入", "$90", "CA", "−"],
 ["Foreign investors buy Econland government bonds 外国人买本国国债", "$210", "CFA", "+"],
 ["A Japanese automaker builds a plant in Econland 日本车企在本国建厂", "$60", "CFA", "+"],
 ["An Econland company builds a factory in Mexico 本国公司在墨西哥建厂", "$40", "CFA", "−"],
 ["Econland residents buy stock in foreign companies 本国居民买外国股票", "$120", "CFA", "−"],
])}
{CH("CA = 630 − 700 + 50 − 90 = −$110 (deficit)　|　CFA = 210 + 60 − 40 − 120 = +$110 (surplus)　|　Check: −110 + 110 = 0 ✓",
    "经常账户 = −110（逆差）；资本与金融账户 = +110（顺差）；两者相加为 0，验证正确。")}

{H3("3.5 How BOP Connects to Other Graphs", "国际收支与其他图的联系")}
{BL([
 ("Higher domestic interest rates → capital inflow → CFA moves toward <b>surplus</b>; the currency appreciates → NX↓ → CA moves toward <b>deficit</b>.", "本国利率上升 → 资本流入 → CFA 趋向<b>顺差</b>；本币升值 → 净出口↓ → CA 趋向<b>逆差</b>。"),
 ("Less FDI into the U.S. → CFA balance↓ → demand for dollars↓ → dollar depreciates → U.S. exports↑, imports↓ → CA balance↑ (Quest Prep #9).", "流入美国的 FDI 减少 → CFA 余额↓ → 美元需求↓ → 美元贬值 → 美国出口↑、进口↓ → CA 余额↑（Quest Prep 第 9 题）。"),
])}
</div>
"""

# ======================== 4. FOREX ========================
S3 = f"""
<div class="page">
{H2("Foreign Exchange Market (Lesson 4.3 / 5.3)", "外汇市场", "4 ·")}
{B("<b>EQ:</b> How do changes in the value of a nation's currency affect a nation? <b>LT:</b> define appreciation &amp; depreciation, graph the FX market, explain its shift factors, and explain how changes affect the whole economy.",
   "<b>核心问题：</b>一国货币价值的变化如何影响这个国家？<b>学习目标：</b>定义升值与贬值、画外汇市场图、解释移动因素、说明汇率变化如何影响整个经济。")}
{H3("4.1 Key Definitions", "关键定义")}
{BL([
 ("<b>FX market</b>: where buyers and sellers exchange the currency of one country for the currency of another.", "<b>外汇市场</b>：买卖双方用一国货币兑换另一国货币的市场。"),
 ("<b>Exchange rate</b>: the price of one currency in terms of another currency (e.g., 17 pesos per dollar).", "<b>汇率</b>：一种货币用另一种货币表示的价格（例如 1 美元 = 17 比索）。"),
 ("<b>Appreciation</b>: a currency becomes <b>more valuable</b> in terms of other currencies (buys more foreign currency). <b>Depreciation</b>: it becomes <b>less valuable</b>.", "<b>升值</b>：一种货币相对其他货币变得<b>更值钱</b>（能换到更多外币）。<b>贬值</b>：变得<b>不值钱</b>。"),
 ("<b>Why people demand a currency</b>: goods, services and assets must be paid for in the currency of the country they come from. To buy Mexican cars you need pesos.", "<b>为什么需要某种货币</b>：商品、服务和资产必须用其来源国的货币支付。想买墨西哥汽车，就需要比索。"),
])}
{H3("4.2 Drawing the Graph", "怎么画外汇市场图")}
{BL([
 ("Label the vertical axis as <b>other currency / this currency</b> (market for dollars: pesos per dollar); horizontal axis = <b>quantity of this currency</b>.", "纵轴写<b>“另一种货币 / 本货币”</b>（美元市场：比索/美元）；横轴写<b>本货币的数量</b>。"),
 ("Demand slopes down, supply slopes up; their intersection is the equilibrium exchange rate e.", "需求向下倾斜，供给向上倾斜，交点就是均衡汇率 e。"),
 ("Each transaction shows up on <b>both</b> graphs: demand for one currency↑ ⇔ supply of the other currency↑. The two currencies always move in <b>opposite</b> directions.", "每笔交易会同时出现在<b>两张</b>图上：一种货币需求↑ ⇔ 另一种货币供给↑。两种货币的价值总是<b>反向</b>变动。"),
])}
{BOX(B("<b>Two guiding questions</b> — Q1: What currency is needed to buy the desired good, service or asset? → <b>demand for that currency↑</b> (it appreciates). Q2: What currency has to be supplied to get it? → <b>supply of that currency↑</b> (it depreciates).",
       "<b>两个必问问题</b>——问题 1：想买的商品、服务或资产需要哪种货币？→ <b>那种货币的需求↑</b>（升值）。问题 2：要拿什么货币去换？→ <b>那种货币的供给↑</b>（贬值）。"), "key")}

{H3("4.3 Example 1: U.S. Increases Demand for Cars from Mexico", "例 1：美国增加对墨西哥汽车的需求")}
{B("Mexico is the top source of imported cars into the U.S. Q1: which currency is needed? <b>Pesos</b> → demand for pesos↑. Q2: which currency is supplied? <b>Dollars</b> → supply of dollars↑. Result: <b>peso appreciates, dollar depreciates</b>.",
   "墨西哥是美国进口汽车的最大来源国。问题 1：需要哪种货币？<b>比索</b> → 比索需求↑。问题 2：拿什么去换？<b>美元</b> → 美元供给↑。结果：<b>比索升值，美元贬值</b>。")}
{FIG([(g_fx("Pesos/$", "Q of Dollars", "S+", "D$", "S$1", "", "S$2"), "Market for dollars: S$ shifts right → dollar depreciates (e1 → e2).", "美元市场：美元供给右移 → 美元贬值。"),
      (g_fx("$/Peso", "Q of Pesos", "D+", "D₱1", "S₱", "", "D₱2"), "Market for pesos: D₱ shifts right → peso appreciates.", "比索市场：比索需求右移 → 比索升值。")])}

{H3("4.4 What Shifts the FX Market", "外汇市场的移动因素")}
{TABLE(["Factor 因素", "Effect on country A's currency A 国货币的变化"], [
 ["<b>Tastes / demand for a country's goods</b><br><span class='cn'>对一国产品的偏好与需求</span>", "Foreigners want more of A's goods → demand for A's currency↑ → A appreciates. A's residents want more foreign goods → supply of A's currency↑ → A depreciates.<br><span class='cn'>外国人更想买 A 国商品 → A 币需求↑ → A 币升值。A 国人更想买外国商品 → A 币供给↑ → A 币贬值。</span>"],
 ["<b>Relative interest rates</b> (most tested)<br><span class='cn'>相对利率（最常考）</span>", "A's real interest rate↑ → higher return on investment → foreigners buy A's bonds → demand for A's currency↑ → <b>A appreciates</b>. Rate↓ → capital leaves → A depreciates.<br><span class='cn'>A 国实际利率↑ → 投资回报更高 → 外国人买 A 国债券 → A 币需求↑ → <b>A 币升值</b>。利率↓ → 资本流出 → 贬值。</span>"],
 ["<b>Relative income</b><br><span class='cn'>相对收入</span>", "A's income↑ → A's residents buy more imports → supply of A's currency↑ → A depreciates (higher income = higher demand for foreign goods).<br><span class='cn'>A 国收入↑ → 进口更多 → A 币供给↑ → A 币贬值。</span>"],
 ["<b>Relative price levels (inflation)</b><br><span class='cn'>相对价格水平（通胀）</span>", "A has higher inflation → A's goods more expensive → foreigners buy less, A imports more → A depreciates.<br><span class='cn'>A 国通胀更高 → A 国商品更贵 → 外国少买、A 国多进口 → A 币贬值。</span>"],
 ["<b>Government trade policy</b> (tariffs, quotas)<br><span class='cn'>政府贸易政策（关税、配额）</span>", "A puts a tariff on imports → A's residents buy fewer foreign goods → supply of A's currency↓ → A appreciates.<br><span class='cn'>A 国加征进口关税 → 少买外国货 → A 币供给↓ → A 币升值。</span>"],
 ["<b>Speculation / expectations</b><br><span class='cn'>投机与预期</span>", "People expect A's currency to rise → buy it now → demand↑ → A appreciates.<br><span class='cn'>预期 A 币会升值 → 现在就买 → 需求↑ → 升值。</span>"],
])}

{H3("4.5 Connections to AD-AS (short run)", "与 AD-AS 的联系（短期）")}
{CH("Appreciated currency (stronger; our goods MORE expensive to foreigners) → exports↓ imports↑ → NX↓ → AD↓ → PL↓, output↓, unemployment↑",
    "本币升值（更强；本国商品对外国人更贵）→ 出口↓、进口↑ → 净出口↓ → AD↓ → 价格↓、产出↓、失业↑")}
{CH("Depreciated currency (weaker; our goods LESS expensive) → exports↑ imports↓ → NX↑ → AD↑ → PL↑, output↑, unemployment↓",
    "本币贬值（更弱；本国商品更便宜）→ 出口↑、进口↓ → 净出口↑ → AD↑ → 价格↑、产出↑、失业↓")}

{H3("4.6 Example 2: The Fed Enacts Contractionary Monetary Policy", "例 2：美联储实施紧缩性货币政策")}
{CH("Contractionary (limited: sell bonds / raise discount rate / raise reserve requirement; ample: raise IORB) → MS↓ → U.S. interest rates↑ → foreigners want U.S. assets → demand for $↑ and supply of pesos↑ → dollar APPRECIATES, peso depreciates → U.S. NX↓ → AD↓",
    "紧缩（有限准备金：卖债券/提高贴现率/提高准备金率；充足准备金：提高 IORB）→ 货币供给↓ → 美国利率↑ → 外国人想买美国资产 → 美元需求↑、比索供给↑ → 美元升值、比索贬值 → 美国净出口↓ → AD↓")}
{CH("Expansionary (buy bonds / lower rates) → MS↑ → interest rates↓ → capital flows out → supply of $↑ → dollar DEPRECIATES → NX↑ → AD↑; CFA → deficit, CA → surplus",
    "扩张（买债券/降息）→ 货币供给↑ → 利率↓ → 资本流出 → 美元供给↑ → 美元贬值 → 净出口↑ → AD↑；CFA 趋向逆差，CA 趋向顺差")}
{CH("Government budget deficit → more borrowing → real interest rate↑ → capital inflow → currency APPRECIATES (ForEx MCQ #5)",
    "政府预算赤字 → 借款增加 → 实际利率↑ → 资本流入 → 本币升值（ForEx MCQ 第 5 题）")}
{BOX(B("<b>White-board check</b>: America and Mexico are trading partners. Using the FX graph for Mexico, show the impact of a higher real interest rate in America. <b>Answer</b>: Mexican investors want U.S. assets, so they need dollars and supply pesos → <b>supply of pesos shifts right → the peso depreciates</b> (the dollar appreciates).",
       "<b>白板题</b>：美国和墨西哥是贸易伙伴。用墨西哥比索的外汇图显示美国实际利率上升的影响。<b>答案</b>：墨西哥投资者想买美国资产，需要美元，于是拿比索去换 → <b>比索供给右移 → 比索贬值</b>（美元升值）。"))}
{BOX(B("<b>Keeping the exchange rate fixed (intervention)</b>: if our currency has appreciated and the central bank wants it back → <b>sell our currency and buy foreign currency</b> (raises the supply of ours). If our currency has depreciated → buy our currency and sell foreign currency.",
       "<b>维持汇率不变（干预）</b>：如果本币升值而央行想让它回到原值 → <b>卖出本币、买入外币</b>（增加本币供给）。如果本币贬值 → 买入本币、卖出外币。"))}
<p class="small">Video question from class 课堂视频问题: What drives countries to manipulate their currency? → A weaker currency makes exports cheaper and boosts NX, output and jobs. 为什么国家会操纵汇率？→ 本币弱一点，出口更便宜，可以提高净出口、产出和就业。</p>
</div>
"""

# ======================== 5. MONETARY NEUTRALITY ========================
S4 = f"""
<div class="page">
{H2("Monetary Neutrality &amp; Bigger Connections (Lesson 5.4)", "货币中性与连锁反应", "5 ·")}
{B("<b>Bigger connections</b>: when one graph shifts, it changes variables like GDP, the price level or interest rates. Those changes then cause other graphs to shift. In AP Macro every model is linked — one movement leads to another.",
   "<b>连锁反应</b>：一张图移动会改变 GDP、价格水平或利率等变量，这些变化又会让其他图移动。AP 宏观里所有模型都是连在一起的——一个变化引发另一个变化。")}
{BOX(B("<b>Monetary neutrality</b>: changes in the money supply have <b>no real effect on real GDP (or unemployment) in the long run</b> — they only change the price level (nominal variables). In plain English: printing money gives the economy a temporary “sugar rush.” In the short run people spend more and firms produce more. In the long run wages and prices rise, so the economy produces the same amount as before, just at higher prices. <b>Significance: monetary policy is most powerful in the short run.</b>",
       "<b>货币中性</b>：货币供给的变化<b>在长期对实际 GDP（或失业）没有实际影响</b>，只改变价格水平（名义变量）。通俗讲：多印钱只是给经济一次短暂的“糖分冲击”——短期人们多花钱、企业多生产；长期工资和价格都上涨，经济生产的东西和以前一样多，只是价格更高。<b>意义：货币政策在短期最有效。</b>"), "key")}
{H3("5.1 Short-Run vs Long-Run Chains (Limited Reserves)", "短期与长期传导链（有限准备金）")}
{CH("EXPANSIONARY (for a recessionary gap) — SR: ↑MS → ↓r → ↑I → ↑AD → ↑real GDP, ↑PL　|　LR: nominal wages rise → ↓SRAS → real GDP back to YF, PL even higher",
    "扩张性（用于衰退缺口）——短期：货币供给↑ → 利率↓ → 投资↑ → AD↑ → 实际 GDP↑、价格↑　|　长期：名义工资上涨 → SRAS↓ → 实际 GDP 回到 YF，价格更高")}
{CH("CONTRACTIONARY (for an inflationary gap) — SR: ↓MS → ↑r → ↓I → ↓AD → ↓real GDP, ↓PL　|　LR: nominal wages fall → ↑SRAS → real GDP back to YF, PL even lower",
    "紧缩性（用于通胀缺口）——短期：货币供给↓ → 利率↑ → 投资↓ → AD↓ → 实际 GDP↓、价格↓　|　长期：名义工资下降 → SRAS↑ → 实际 GDP 回到 YF，价格更低")}
{B("In both cases the changes to real GDP cancel out in the long run, but the price level changes. <b>Ample-reserves version</b>: replace “↑MS / buy bonds” with “lower administered rates (IORB)”; the rest of the chain is the same.",
   "两种情况下，实际 GDP 的变化在长期都会抵消，只有价格水平改变。<b>充足准备金版本</b>：把“货币供给↑/买债券”换成“降低管理利率（IORB）”，其余链条相同。")}
{FIG([(g_mn(), "Expansionary monetary policy: E1 → E2 (short run, Y↑) → E3 (long run, back at YF, only PL higher).", "扩张性货币政策：E1 → E2（短期产出↑）→ E3（长期回到 YF，只剩价格更高）。"),
      (g_money_limited(), "Step 1 happens in the money market: MS↑ lowers the interest rate.", "第一步发生在货币市场：货币供给↑使利率下降。")])}
{BOX(B("<b>Check for understanding (slide)</b>: banking system with limited reserves, economy in long-run equilibrium. How does an increase in the money supply affect unemployment? <b>Answer E</b>: unemployment falls <b>below</b> the natural rate in the short run and rises <b>back to</b> the natural rate in the long run (move up along SRPC, then SRPC shifts right as expectations adjust).",
       "<b>课件检测题</b>：有限准备金体系，经济处于长期均衡。货币供给增加如何影响失业？<b>答案 E</b>：短期失业降到自然失业率<b>以下</b>，长期<b>回升到</b>自然失业率（先沿 SRPC 向左上移动，预期调整后 SRPC 右移）。"))}
{H3("5.2 Economic Growth", "经济增长")}
{B("<b>Economic growth</b> is best defined as a <b>sustained increase in real GDP per capita</b> (5.4 Worksheet #7). On graphs: LRAS shifts right / PPC shifts out. Sources: more physical capital, more human capital (education and training), better technology, higher productivity. Note that monetary policy cannot create long-run growth (neutrality); growth comes from the supply side.",
   "<b>经济增长</b>最准确的定义是<b>人均实际 GDP 的持续增长</b>（5.4 练习第 7 题）。在图上表现为 LRAS 右移 / 生产可能性曲线外移。来源：更多物质资本、更多人力资本（教育和培训）、更好的技术、更高的生产率。注意货币政策无法创造长期增长（货币中性），增长来自供给侧。")}
{H3("5.3 Putting It All Together: One Complete Example", "串联所有图：一个完整例子")}
{CH("① Money market: Fed buys bonds → MS shifts right → nominal interest rate↓<br>② AD-AS: I↑ → AD↑ → PL↑, real GDP↑<br>③ Phillips curve: move up/left along SRPC (inflation↑, unemployment↓)<br>④ FX market: lower U.S. rates → capital flows out → supply of $↑ → dollar depreciates → exports↑ imports↓ → NX↑ → AD↑ again<br>⑤ BOP: CFA moves toward deficit, CA toward surplus<br>⑥ Long run: nominal wages↑ → SRAS↓ → output back to YF, unemployment back to NRU (SRPC shifts right); only the price level is higher (monetary neutrality)",
    "① 货币市场：美联储买债券 → 货币供给右移 → 名义利率↓<br>② AD-AS：投资↑ → AD↑ → 价格↑、实际 GDP↑<br>③ 菲利普斯曲线：沿 SRPC 向左上（通胀↑、失业↓）<br>④ 外汇市场：美国利率下降 → 资本流出 → 美元供给↑ → 美元贬值 → 出口↑、进口↓ → 净出口↑ → AD 再次↑<br>⑤ 国际收支：CFA 趋向逆差，CA 趋向顺差<br>⑥ 长期：名义工资↑ → SRAS↓ → 产出回到 YF，失业回到 NRU（SRPC 右移）；只有价格水平更高（货币中性）")}
</div>
"""

# ======================== 6. 2008 ========================
S5 = f"""
<div class="page">
{H2("The 2008 Financial Crisis", "2008 金融危机", "6 ·")}
{B("<b>Why study it?</b> It is a real-world example of how the economy functions, how financial markets can fail, and how decisions by consumers, banks, businesses, investors and government can interact to create a major downturn. The goal is to understand why it happened, how it affected the economy, how policymakers responded, and what lessons we can learn.",
   "<b>为什么学？</b>这是一个真实案例，展示经济如何运行、金融市场如何失灵，以及消费者、银行、企业、投资者和政府的决策如何相互作用，造成严重衰退。目标是理解它为什么发生、如何影响经济、政策制定者如何应对，以及我们能学到什么教训。")}
{TABLE(["Concept 概念", "Connection to 2008 与 2008 的联系"], [
 ["Aggregate demand 总需求", "Falling consumption, investment and confidence → AD shifts left → recessionary gap.<br><span class='cn'>消费、投资和信心下降 → AD 左移 → 衰退缺口。</span>"],
 ["Unemployment 失业", "Firms cut production and laid off workers → cyclical unemployment↑ (down/right along SRPC).<br><span class='cn'>企业减产裁员 → 周期性失业上升（沿 SRPC 向右下）。</span>"],
 ["Banking &amp; financial markets 银行与金融市场", "Risky lending (subprime mortgages), excessive borrowing and financial instability led to collapse.<br><span class='cn'>高风险放贷（次级抵押贷款）、过度借贷和金融不稳定导致崩溃。</span>"],
 ["Fiscal policy 财政政策", "Government spending, assistance programs and economic stimulus (expansionary).<br><span class='cn'>政府支出、救助计划和经济刺激（扩张性）。</span>"],
 ["Monetary policy 货币政策", "The Fed cut interest rates to near zero and used unconventional policies such as quantitative easing (buying large amounts of bonds).<br><span class='cn'>美联储把利率降到接近零，并使用量化宽松等非常规政策（大量买入债券）。</span>"],
 ["GDP &amp; growth GDP 与增长", "Output fell and growth slowed; the recovery was slow.<br><span class='cn'>产出下降，增长放缓，复苏缓慢。</span>"],
 ["Incentives &amp; risk 激励与风险", "Institutions, borrowers and investors responded to incentives that sometimes encouraged excessive risk-taking.<br><span class='cn'>金融机构、借款人和投资者对激励做出反应，这些激励有时鼓励了过度冒险。</span>"],
])}
{H3("6.1 The Three Sources and Their Questions", "三个资料来源和对应问题")}
{BL([
 ("<b>From the housing bubble to the slow recovery, 2000–2014</b>: To what extent should the government intervene in a crisis to protect the economy and ordinary Americans, even if that means using taxpayer money to rescue the institutions responsible?", "<b>从房地产泡沫到缓慢复苏（2000–2014）</b>：政府应在多大程度上干预危机来保护经济和普通美国人，即使这意味着用纳税人的钱救助造成危机的金融机构？"),
 ("<b>The Financial Crisis Inquiry Commission Report (2011)</b>: To what extent was the crisis caused by individual decisions and failures in financial regulation, versus broader economic forces?", "<b>金融危机调查委员会报告（2011）</b>：危机在多大程度上是由个人决策和金融监管失败造成的，而不是更广泛的经济力量？"),
 ("<b>Two presidents on the crisis (2008–2010)</b>: How did Presidents George W. Bush and Barack Obama differ in their approaches, and what does that reveal about the role of government in managing a crisis?", "<b>两位总统谈危机（2008–2010）</b>：布什和奥巴马的应对方式有何不同？这揭示了政府在管理经济危机中的什么角色？"),
], ordered=True)}
{H3("6.2 Guiding Discussion Questions", "讨论引导问题")}
{BL([
 ("How can excessive borrowing and debt create instability for individuals, businesses and the economy?", "过度借贷和债务如何给个人、企业和整个经济带来不稳定？"),
 ("Why can a collapse of confidence in financial markets be as damaging as the loss of wealth itself? (Expectations shift AD.)", "为什么金融市场信心崩溃的破坏力可能和财富损失本身一样大？（预期是 AD 的移动因素。）"),
 ("How does a recession affect different groups of people unequally?", "衰退为什么对不同群体的影响不均等？"),
 ("What does 2008 reveal about risk, reward and responsibility in a market economy?", "2008 揭示了市场经济中风险、回报与责任之间的什么关系？"),
 ("How can decisions made in good times create long-term consequences in bad times?", "繁荣时期的决策如何在衰退时期造成长期后果？"),
 ("To what extent should individuals be held responsible when broader conditions contribute to their hardship?", "当整体经济环境导致困境时，个人应在多大程度上为自己的财务决策负责？"),
 ("How can a crisis reshape public trust in banks, businesses, government and the economic system?", "金融危机如何重塑公众对银行、企业、政府和经济体系的信任？"),
 ("Does economic recovery mean individuals, families and communities have recovered?", "经济复苏是否意味着个人、家庭和社区也已经恢复？"),
])}
{B("<b>Grading</b>: round-table discussion — use evidence, cite sources, keep the discussion flowing (ask and answer questions, invite quiet peers in, present the other side), eye contact and voice, and a completed annotated common source.",
   "<b>评分</b>：小组圆桌讨论——用证据发言、引用来源、保持讨论流畅（提问、回应、邀请没发言的同学、提出反方观点）、眼神交流和音量、完成批注的共同来源。")}
</div>
"""
