# 第 8 章「存疑」复核记录（据原书 PDF 逐条核对）

核对范围：`proofread_20261106/reports/doubts_raw.md` 中 `## ch8（10 条）` 一节，逐条（含条内并列的小点）核对。
核对依据：*Electrochemical Systems* (Newman & Balsara, 4th ed.) 原书 PDF，用 `proofread_20261106/pdfprobe.py` 抽取原文；分式/上下标被拆碎的公式（习题 8.1(a)、8.2）用 `--render` 以 300 dpi 渲染原页目视核对结构。
页码写法：「PDF 索引页 / 原书印刷页」。本章换算关系为 `印刷页 = PDF 索引页 − 23`（如 PDF 195 = p.172）。

**块号说明**：存疑清单沿用**英文抽取块号**（`extracted_en/ch8_en.md`）。英文抽取比译文多 3 块，差额已全部查清：

| 差额 | 原因 | 影响 |
|---|---|---|
| EN 1 `ELECTRODE KINETICS` | 页眉残留，译文未收 | 前半章 EN → ZH = **−1** |
| EN 325（习题 8.2） | **上一阶段被误删**（见第 8 条） | 习题区 EN 322 起为 −1，EN 326 起为 **−2** |
| EN 432 `345-461.` | 文献 29 的起止页被抽成独立块，译文已并入该条 | 参考文献区不再有独立块 |

因此：正文段 EN n = ZH n−1（如 EN 129 = ZH 128）；习题段 EN 358/363/366 = ZH 356/361/364。本记录同时给出两种编号。

## 总览

| # | 条目（摘录） | 原书页码 | 结论 | 处理 |
|---|---|---|---|---|
| 1 | Helmholtz / Arrhenius 改英文，与术语表音译不一致 | 171、172 | 需改 | 统一为「亥姆霍兹」「阿雷尼乌斯」，`@@56`、`@@64` |
| 2 | 块 59（ZH 58）"A Simple Stoichiometry" 未作标题 | 172 | 需改 | 确认原书为独立粗体小标题，改为 `**简单的化学计量关系**`，`@@58` |
| 3 | 块 2（ZH 1）「多相电极反应」 | 167 | 符合 | 保留原样 |
| 4 | [129]（ZH 128）「该值为 0.3」「$0.1\,\text{mol}$/l」 | 177 | 符合 | 保留原样 |
| 5 | [131]（ZH 130）「常规反应级数的表观形式便得以恢复」 | 177 | 需改 | 改「上述情形以及常规反应级数便会重新显现」，`@@130` |
| 6 | 195（ZH 194）"Three Steps Together" 与正文并段 | 182 | 需改 | 改为 `**三步合并**` 小标题；186/190/263 连接词块经核符合 |
| 7 | 258（ZH 257）`$k_{al}$`；244（ZH 243）ferrous alloys；205（ZH 204）λ₁ 分母 k_f | 188、187、183 | 符合 | 三处均与原书一致，保留原样 |
| 8 | [324]（ZH 323）习题 8.1(c) 与习题 8.2 并段 | 195 | 需改 | 复核时发现 8.2 整段已从译文丢失，按原文补回（见下），`@@!323` |
| 9 | [321]、[324] 行内公式乱码 | 195 | 需改 | 按原书渲染图重写 8.1(a)、8.2 两式，`@@!320`、`@@!323` |
| 10 | 356/361/364 中 `$K_{4}?$`、`$\beta_{l}?$`、`$= 14).$` | 198、198、199 | 需改 | 问号/右括号移出公式，`@@!356`、`@@!361`、`@@!364` |

结果：核对点 10 个（其中 7 条需改、3 条符合）；**散文修正 10 块**（56、58、64、130、194、320、323、356、361、364，其中 5 块用 `!` 覆盖公式）；**`$$` 块补丁 0 块**；**无法确证 0 条**。全文仍为 440 块（未插入/删除块）。

## 逐条说明

### 1. Helmholtz / Arrhenius 用英文名还是音译

- **原文页码**：p.171（PDF 194）"…the metal surface and the inner and outer Helmholtz planes."、「Figure 8.2 … from the outer Helmholtz plane can be adsorbed at the inner Helmholtz plane」（p.172）；p.172（PDF 195）"The rate constants $k_a$ and $k_c$ would be expected to show an Arrhenius dependence on temperature… the exponential factors together represent Arrhenius rate constants with potential-dependent activation energies."
- **核对结论**：需改（属**章内不一致**，非原书问题）。原书确实用人名英文，故英文与音译都不算错译；但：
  - 术语表 `electrochemistry_glossary.json` 定为「内亥姆霍兹面 (IHP)」「外亥姆霍兹面 (OHP)」；
  - 全库 `book_zh.md` 中「亥姆霍兹」43 处、`Helmholtz` 仅 4 处（且多为图注/未译英文句）；
  - 本章自身也不统一：ZH 56 用「内 Helmholtz 平面/外 Helmholtz 平面」（4 处），而 ZH 228、333、336 用「内/外亥姆霍兹平面」（5 处）；`Arrhenius` 2 处，而全库旧译在此同一句作「阿雷尼乌斯依赖」「阿雷尼乌斯速率常数」。
  同一句里把 same plane 译成两种写法属硬伤，故统一回音译。
- **处理**：`@@56` 4 处改为「内亥姆霍兹平面/外亥姆霍兹平面」（与本章 333/336 既有写法一致）；`@@64` 2 处改为「呈阿雷尼乌斯依赖」「阿雷尼乌斯速率常数」（同时去掉拉丁词两侧的空格）。公式一 token 未动，两块走普通校验通过。

### 2. 块 59（ZH 58）"A Simple Stoichiometry"

- **原文页码**：p.172（PDF 195）。
- **原文**：`A Simple Stoichiometry` ／ `Let us write a redox reaction as` ／ `O + ne− ⇌ R, (8.15)`
- **核对结论**：需改（版式）。原书此行是**独立成行的无编号小标题**，字体为 `NimbusSanL-Bold` 10 pt（用 `page.get_text('dict')` 查得），与同章「Second Example—The HV Mechanism」「Solution」同级。译文仅以空格与正文分隔，层级丢失。本章既有体例正是 `**标题**`＋全角空格（ZH 169「**第二个例子——HV 机理**　」、ZH 170「**解**　」），故照此处理即可，无须新增标题块。
- **处理**：`@@58`，改为「**简单的化学计量关系**　我们把氧化还原反应写成」。块首仍非 `#`，不触发标题层级校验。

### 3. 块 2（ZH 1）标题「多相电极反应」

- **原文页码**：p.167（PDF 190）：`8.1  HETEROGENEOUS ELECTRODE REACTIONS`。
- **核对结论**：符合。「heterogeneous」在本章语境指反应发生在异相界面，译「多相」与译「异相」皆通行；术语表未收此词，全库用「多相」2 处、「异相」0 处。原书既不能判定中文用词，按「宁少勿滥」保留现译。
- **处理**：不改。

### 4. [129]（ZH 128）「该值为 0.3」与「$0.1\,\text{mol}$/l」

- **原文页码**：p.177（PDF 200）。
- **原文**：`A value of γ (in equation 8.40) of 0.6 was obtained for the deposited electrodes and a value of 0.3 for the helium-prepared electrode. … and take i0 equal to 1 mA/cm2 for a cupric ion concentration of 0.1 mol/l.`
- **核对结论**：符合。① 后半句承前省略的正是 γ，译文「对于氦中制备的电极，该值为 0.3」回指准确；若强行补写 `$\gamma$` 反而与英文行内公式集合不符（本条不需改）。② 原书排印即 `0.1 mol/l`，`l`（升）在正文中、不在数学式内，译文 `$0.1\,\text{mol}$/l` 与之一致；此处不宜强行并入公式。
- **处理**：不改。

### 5. [131]（ZH 130）「常规反应级数的表观形式便得以恢复」

- **原文页码**：p.177（PDF 200）。
- **原文**：`… With some approximations, this situation and the appearance of the conventional reaction orders is restored when the total overpotential is used instead of the surface overpotential; see Problem 20.4.`
- **核对结论**：需改（语义）。`appearance` 在此为「显现、出现」，不是「表观」（apparent）。全句意为：在若干近似下，若以总过电位代替表面过电位，则「阳极贡献与铜离子浓度无关」这一情形、以及常规反应级数的显现都会恢复。原译「表观形式便得以恢复」把 `appearance` 误作 `apparent`，且「这一情形」指代略虚。
- **处理**：`@@130`，改为「在若干近似下，若用总过电位代替表面过电位，上述情形以及常规反应级数便会重新显现；参见习题 20.4。」（`Problem 20.4` 原书如此，译文「习题 20.4」与本节标题「## 习题」体例一致，未动。）

### 6. 195（ZH 194）"Three Steps Together" 与 186/190/263 连接词块

- **原文页码**：p.182（PDF 205）；连接词块分别在 p.182（`where`，式 8.63 前）、p.182（`and`，式 8.65 前）、p.188（`and`，式 8.88 前）。
- **原文**：`Three Steps Together` ／ `The above two examples show how to simplify the reaction mechanism by considering one step to be rate determining and another to be equilibrated, with the third step being of negligible importance. This leads to a total of six mechanisms that can be created from the three steps.`
- **核对结论**：需改（版式）。原书此行同上条，为独立成行的粗体小标题（`NimbusSanL-BoldItal` 10 pt，位置 x=49.7，与「A Simple Stoichiometry」同栏同层）。正文部分与原书逐句对应，无漏译。另 186/190/263 三个「被行间公式切碎后残留的连接词单段」（`where`/`and`/`and`）核查后均与原书一致——ZH 185「其中」、ZH 189「以及」、ZH 262「以及」，属正常切分，不需改动。
- **处理**：`@@194`，改为「**三步合并**　上述两个例子表明……」（标题措辞保留原译，只补层级与分隔）。

### 7. 258（ZH 257）`$k_{al}$`；244（ZH 243）ferrous alloys；205（ZH 204）λ₁ 分母 k_f

- **原文页码**：p.188（PDF 211）；p.187（PDF 210）；p.183（PDF 206，式 8.67）。
- **原文**：
  - `There are eight rate constants kl, but we generally prefer to count four rate constants kal and four thermodynamic equilibrium constants Kl = kal/kcl.`
  - `Surface oxides are also responsible for the passivation characteristics of ferrous alloys.`
  - `λ1 = ka1/(kf Γmax),  λ2 = kc2/kc1`
- **核对结论**：符合，三处皆无须改。① 式中的 `k_al` 即原书 `kal`（a=anodic, l=序号 1 的 OCR 形），译文「四个速率常数 $k_{al}$ 和四个热力学平衡常数 $K_{l} = k_{al}/k_{cl}$」与原书一致，`$k_{al}$` 位置也已正确（在「四个速率常数」之后）。② `ferrous alloys` 译「铁基合金」准确——中文「铁合金」多指 ferroalloy（铁与合金元素组成的中间合金），反而易混，故**不改**。③ 式 8.67 的 λ₁ 分母确为 `k_f Γ_max`（与式 8.68 的 `P = (k_b/k_f) p_H2` 同一 k_f/k_b 体系），译文 `$k_{a1}/(k_{f}\Gamma_{max})$` 正确。
- **处理**：不改。

### 8. [324]（ZH 323）习题 8.1(c) 与习题 8.2 并段

- **原文页码**：p.195（PDF 218）。
- **原文**（PDF 文本可直接读出，结构清楚）：
  - `(c) Show that this expression reduces to equation 8.6 when kc2 and ka2/cCu2+ are much larger than kc3 and ka3.`
  - `8.2  Develop the analog of equation 8.24 with consideration of the Frumkin correction, i = i0 exp[(FΦ2/RT)(βn − Σi ziqi)]{exp[(1−β)nF ηs/RT] − exp(−βnF ηs/RT)}, where the composition dependence of i0 is given by equation 8.30.`
- **核对结论**：需改，且**发现比存疑更严重的问题**：复核时译文里习题 8.2 **整段已不存在**。查 `reports/apply_log.jsonl` 与 `fixes/applied/ch8_165910/165929/165936.json` 可知上一阶段的处理链：先用 `+323` 把 8.2 插为独立段（此时原合并段在 323、新插的 8.2 在 324）；随后 `!323` 把 323 改写为只剩 (c)（**8.2 自此从该段消失**），同批的 `324:""` 删除请求因公式校验被拒（`apply_log` 中有该条 rejected 记录，missing 恰为 8.2 的公式）；紧接着 `!324:""` 带 `!` 覆盖，把 324 位上的 8.2 段删掉——两处合起来使 8.2 全文丢失（英文 443 块中 EN 325 因此无对应）。原书此处 8.1(c) 与 8.2 分明是两个独立条目，故：
  - 合并本身应拆开（存疑成立）；
  - 但当前状态不是「并段」，而是「缺段」，必须先把内容补回。
- **处理**：本阶段规则禁止插入/删除块，故把 8.2 的完整译文补回 ZH 323 段末（恢复到存疑清单所述「合为一段」的状态），用 `@@!323` 覆盖（公式集合必然变化，理由即本条）。新文本为：`(c) 证明当 $k_{c2}$ 与 $k_{a2}/c_{Cu^{2+}}$ 远大于 $k_{c3}$ 与 $k_{a3}$ 时，该表达式简化为方程 8.6。8.2 在考虑 Frumkin 修正的情况下，推导方程 8.24 的类似式：<式 8.2>，其中 $i_{0}$ 的组成依赖性由方程 8.30 给出。`
- **遗留建议**：下一阶段应把「8.2 …」一句拆为独立块（并删除本段的合并），届时块数 440 → 441，与英文 443 的差额只剩页眉 1 块与文献页码残片 1 块。

### 9. [321]、[324] 行内公式乱码（习题 8.1(a)、8.2）

- **原文页码**：p.195（PDF 218）。
- **原文**（渲染 300 dpi 目视核对，分式层级确定）：
  - 8.1(a)：
    $$i=\frac{i_{0}\left\{\exp\left[\frac{(2-\beta_{3})F}{RT}\eta_{s}\right]-\exp\left(-\frac{\beta_{3}F}{RT}\eta_{s}\right)\right\}}{1+\frac{k_{a3}}{k_{c2}}\left[\frac{k_{c3}k_{c2}}{k_{a3}k_{a2}}c_{Cu^{2+}}\exp\left(\frac{2F}{RT}\eta_{s}\right)\right]^{(1+\beta_{2}-\beta_{3})/2}}$$
    即分母为 `1 + (ka3/kc2)[…]^{(1+β2−β3)/2}`，指数只作用于方括号内的乘积项，不是整个分母。
  - 8.2：$i=i_{0}\exp\left[\frac{F\Phi_{2}}{RT}\left(\beta n-\sum_{i}z_{i}q_{i}\right)\right]\left\{\exp\left[\frac{(1-\beta)nF}{RT}\eta_{s}\right]-\exp\left(-\frac{\beta nF}{RT}\eta_{s}\right)\right\}$
- **核对结论**：需改。英文抽取把两式彻底压平：8.1(a) 只剩 `{ [ ] ( )}`、`$i =^{RT}^{RT}$`、`$+_{k_{c2}}^{k_{a3}}$`、`[_{k_{a3}k_{a2}}^{k_{c3}k_{c2}}$` 之类碎片（分子分母、上下标全部按行序堆叠）；8.2 只剩 `$F\Phi_{2} (1 - \beta)nF \beta nF$`、`$^{0} RT_{i}^{i}^{i} RT^{s} RT^{s}$`。二者均无法从抽取结果判断结构，必须依渲染图重建。
- **处理**：`@@!320`（8.1(a) 整式按上图重写，`\frac` 嵌套 3 层与原书一致）、`@@!323`（8.2 式见上条）。两块的公式集合与原英文块必然不同，故用 `!` 覆盖并在本记录说明理由。中文部分（含「其中 $\eta_{s}$ 由方程 8.21 给出…」）未改。

### 10. 356（ZH 356）、361（ZH 361）、364（ZH 364）标点被并入公式

- **原文页码**：p.198（PDF 221，习题 8.12、8.15(a)）；p.199（PDF 222，习题 8.15(d)）。
- **原文**：
  - `What are the units of K1 and K4? Take into account the defining equations 8.80 and 8.83…`
  - `(a) Write down the four additional kinetic equations. What assumption are you likely to make for the symmetry factors βl?`
  - `…the concentration of OH− ions is very small in the acid solutions and that of H+ ions is very small in the basic solution (pH = 14).)`
- **核对结论**：需改（三处同型）。三处的 `?`、`).` 都是**句子标点**，被抽取并入了行内公式：① ZH 356 于是变成「$K_{1}$ 和 $K_{4}?$ 的单位是什么？」——句中冒出问号；② ZH 361 变成「对称因子 $\beta_{l}?$ 作出什么假设？」，同样句中问号；③ ZH 364 变成「碱性溶液（pH $= 14).$ 中 $H^{+}$ 离子浓度很小」——右括号与句点都落在公式里，且原书该句以 `(pH = 14).` 收尾、最外层 `)` 才是「答案」括注的收尾。
- **处理**：`@@!356`（`$K_{4}?$` → `$K_{4}$`，句末中文问号保留）、`@@!361`（`$\beta_{l}?$` → `$\beta_{l}$`）、`@@!364`（`（pH $= 14).$ 中` → `（pH $= 14$）中`）。三处中文与其余公式均未动；因改动落在 `$...$` 内部，用 `!` 覆盖。

## 附注（清单外，本次未改动）

1. 本章「习题/问题」两种称法并存（ZH 196「见问题 8.1」、ZH 163「见习题 8.10」、ZH 319 节标题「## 习题」）。存疑清单未涉及，且 `PROBLEMS` 的节标题已作「习题」，故未擅改；若全书统一为「问题」，需整章回改。
2. 习题 8.1(b) 的 `$2.303RT/(1 - \beta_{2})F$`（ZH 321）与英文抽取 `$2.303RT/(1 $- \beta_{2})F$` 略有差异（译文把 `$` 合并成一段），语义无误，未动。
3. 参考文献区 EN 432 的 `345-461.` 为文献 29 的起止页残片，译文已并入该条，属正常合并，未另处理。

## 操作记录

- `$$` 块：本章存疑不涉及行间公式块，未调用 `patch_blocks.py`，**公式块补丁 0 条**；全文仍为 **440 块**（未插入/删除块）。
- 散文修正：`work/ch8_doubt.fix`（10 条）→ `mkfix.py ch8`（entries=10）→ `check_fixes.py ch8`（OK 10 / REJECTED 0）→ `align_tool.py apply ch8`（applied=10）。
- 改动块：56、64（第 1 条）、58（第 2 条）、130（第 5 条）、194（第 6 条）、320、323（第 8、9 条）、356、361、364（第 10 条）；其中 320、323、356、361、364 五块因公式/公式内标点变动用 `!` 前缀覆盖，理由已逐条记录。
- 核对用渲染图：`work/_ch8_pg218b.png`（习题 8.1(a) 全式）、`work/_ch8_pg218c.png`（习题 8.2 全式）。
- 未触碰其他章节译文、工作区根目录 `translated_zh\`、`book_zh.*` 及任何既有 `.py` 脚本。
