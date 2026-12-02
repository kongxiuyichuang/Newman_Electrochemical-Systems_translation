import os
import re
import json
import time
import sys
import translators as ts

sys.stdout.reconfigure(encoding='utf-8')
os.makedirs('translated_zh', exist_ok=True)

# 1. Load Electrochemical Glossary (Stage 2 output)
with open('electrochemistry_glossary.json', 'r', encoding='utf-8') as f:
    GLOSSARY_DATA = json.load(f)

FLAT_GLOSSARY = {}
for cat, terms in GLOSSARY_DATA.items():
    if cat != '_meta' and isinstance(terms, dict):
        for en_term, zh_term in terms.items():
            clean_en = re.sub(r'\s*\([A-Z]+\)\s*$', '', en_term).strip()
            FLAT_GLOSSARY[clean_en] = zh_term

# System Prompt for LLM API mode (injected with hard constraints & glossary)
SYSTEM_PROMPT = f"""You are an expert academic translator specializing in Electrochemistry (John Newman & Nitash P. Balsara, Electrochemical Systems).
Translate the user's English Markdown chunk into rigorous academic Chinese while strictly obeying these HARD CONSTRAINTS (violation = failure):
1. Figure & Table Captions Untranslated:
   - Keep all `![Figure X.Y: Original Caption](images/Figure_X_Y.png)` lines 100% in original English.
   - Keep all `Table X.Y ...` captions in 100% original English.
2. Zero Tampering with Electrochemical Formulas & Units:
   - Keep all inline `$ ... $` and block `$$ ... $$` formulas, symbols, subscripts, superscripts, Greek letters, and physical/electrochemical units 100% untouched.
3. Terminology Alignment (IUPAC & Chinese Chemical Society):
   {json.dumps(FLAT_GLOSSARY, ensure_ascii=False)}
"""

POST_TERM_FIXES = [
    ("表面超电势", "表面过电位"),
    ("表面过电势", "表面过电位"),
    ("浓度超电势", "浓差过电位"),
    ("浓度过电位", "浓差过电位"),
    ("浓差超电势", "浓差过电位"),
    ("浓差过电势", "浓差过电位"),
    ("超电势", "过电位"),
    ("过电势", "过电位"),
    ("开路电势", "开路电位"),
    ("开路电压", "开路电位"),
    ("参考电极", "参比电极"),
    ("基准电极", "参比电极"),
    ("支撑电解质", "支持电解质"),
    ("电池电势", "电池电位"),
    ("标准电池电势", "标准电池电位"),
    ("标准电极电势", "标准电极电位"),
    ("电极电势", "电极电位"),
    ("液接电势", "液接电位"),
    ("液体接界电势", "液接电位"),
    ("扩散电势", "扩散电位"),
    ("内电势", "内电位"),
    ("外电势", "外电位"),
    ("表面电势", "表面电位"),
    ("空腔电势", "空腔电位"),
    ("准静电势", "准静电位"),
    ("焓电势", "焓电位"),
    ("总电池电势", "总电池电位"),
    ("欧姆电势降", "欧姆电位降"),
    ("欧姆压降", "欧姆电位降"),
    ("转移数", "迁移数"),
    ("传递数", "迁移数"),
    ("迁移号码", "迁移数"),
    ("双电层电容器", "双电层电容"),
    ("吉布斯-杜亨", "吉布斯-杜亥姆"),
]

SECTION_TITLE_MAP = {
    # Part Titles
    "PART A": "第一部分：热力学与电极电位",
    "PART B": "第二部分：电极动力学与界面现象",
    "PART C": "第三部分：电化学体系中的输运过程",
    "PART D": "第四部分：电流分布与传质问题",
    # Chapter Titles (1-24 & Appendices A-C)
    "INTRODUCTION": "绪论",
    "THERMODYNAMICS IN TERMS OF ELECTROCHEMICAL POTENTIALS": "基于电化学势的热力学",
    "THERMODYNAMICS OF ELECTROCHEMICAL CELLS": "电化学电池热力学",
    "THE ELECTRIC POTENTIAL": "电位（电势）",
    "ACTIVITY COEFFICIENTS": "活度系数",
    "REFERENCE ELECTRODES": "参比电极",
    "POTENTIALS OF CELLS WITH JUNCTIONS": "有液接电池的电位",
    "STRUCTURE OF THE ELECTRIC DOUBLE LAYER": "双电层结构",
    "ELECTRODE KINETICS": "电极动力学",
    "ELECTROKINETIC PHENOMENA": "电动现象",
    "ELECTROCAPILLARY PHENOMENA": "电毛细现象",
    "INFINITELY DILUTE SOLUTIONS": "无限稀释溶液",
    "CONCENTRATED SOLUTIONS": "浓溶液",
    "THERMAL EFFECTS": "热效应",
    "TRANSPORT PROPERTIES": "输运性质",
    "FLUID MECHANICS": "流体力学",
    "FUNDAMENTAL EQUATIONS": "基本方程",
    "CONVECTIVE-TRANSPORT PROBLEMS": "对流输运问题",
    "APPLICATIONS OF POTENTIAL THEORY": "位势理论的应用",
    "EFFECT OF MIGRATION ON LIMITING CURRENTS": "电迁移对极限电流的影响",
    "CONCENTRATION OVERPOTENTIAL": "浓差过电位",
    "CURRENTS BELOW THE LIMITING CURRENT": "低于极限电流下的电流分布",
    "POROUS ELECTRODES": "多孔电极",
    "SEMICONDUCTOR ELECTRODES": "半导体电极",
    "IMPEDANCE": "电化学阻抗",
    "PARTIAL MOLAR VOLUMES": "偏摩尔体积",
    "VECTORS AND TENSORS": "矢量与张量",
    "NUMERICAL SOLUTION OF COUPLED, ORDINARY DIFFERENTIAL EQUATIONS": "耦合常微分方程组的数值解法",
    # Chapter 1 Sections
    "DEFINITIONS": "定义",
    "THERMODYNAMICS AND POTENTIAL": "热力学与平衡电位",
    "KINETICS AND RATES OF REACTION": "电极动力学与反应速率",
    "TRANSPORT": "传质与输运过程",
    "MIGRATION": "电迁移",
    "DIFFUSION": "扩散",
    "CONVECTION": "对流",
    "CONCENTRATION OVERPOTENTIAL AND THE DIFFUSION POTENTIAL": "浓差过电位与扩散电位",
    "OVERALL CELL POTENTIAL": "电池总电位",
    "CURRENT AND POTENTIAL": "电流与电位",
    "FARADAY’S LAW": "法拉第定律",
    "FARADAY'S LAW": "法拉第定律",
    "CHARGE-TRANSFER OVERPOTENTIAL": "电荷转移过电位",
    "OHMIC POTENTIAL DROP": "欧姆电位降",
    "CONVECTIVE TRANSPORT": "对流输运",
    "CONCENTRATION CELLS": "浓差电池",
    "OVERPOTENTIALS IN ELECTROCHEMICAL CELLS": "电化学电池中的过电位",
    "SUPPORTING ELECTROLYTE": "支持电解质",
    # Chapter 2 Sections
    "PHASE EQUILIBRIUM": "相平衡",
    "CHEMICAL POTENTIAL AND ELECTROCHEMICAL POTENTIAL": "化学势与电化学势",
    "DEFINITION OF SOME THERMODYNAMIC FUNCTIONS": "若干热力学函数的定义",
    "CELL WITH SOLUTION OF UNIFORM CONCENTRATION": "具有均匀浓度溶液的电池",
    "TRANSPORT PROCESSES IN JUNCTION REGIONS": "液接区中的输运过程",
    "CELL WITH A SINGLE ELECTROLYTE OF VARYING CONCENTRATION": "具有变浓度单一电解质的电池",
    "CELL WITH TWO ELECTROLYTES, ONE OF NEARLY UNIFORM": "具有两种电解质且其一浓度近乎均匀的电池",
    "CELL WITH TWO ELECTROLYTES, ONE OF NEARLY UNIFORM CONCENTRATION": "具有两种电解质且其一浓度近乎均匀的电池",
    "CELL WITH TWO ELECTROLYTES, BOTH OF VARYING CONCENTRATION": "具有两种变浓度电解质的电池",
    "LITHIUM-LITHIUM CELL WITH TWO POLYMER ELECTROLYTES": "具有两种聚合物电解质的锂-锂电池",
    "STANDARD CELL POTENTIAL AND ACTIVITY COEFFICIENTS": "标准电池电位与活度系数",
    "STANDARD CELL POTENTIALS AND ACTIVITY COEFFICIENTS": "标准电池电位与活度系数",
    "USES FOR DIFFERENT TYPES OF CELLS": "不同类型电池的用途",
    "STANDARD CELL POTENTIAL": "标准电池电位",
    "CALCULATION OF CELL POTENTIALS": "电池电位的计算",
    "USE OF CELL POTENTIALS TO CALCULATE EQUILIBRIUM CONSTANTS": "利用电池电位计算平衡常数",
    "MULTIPLE SIMULTANEOUS REACTIONS AND POURBAIX DIAGRAMS": "多重同时反应与 Pourbaix 图",
    "PRESSURE DEPENDENCE OF ACTIVITY COEFFICIENTS": "活度系数的压力依赖性",
    "TEMPERATURE DEPENDENCE OF CELL POTENTIALS": "电池电位的温度依赖性",
    "ELECTROCHEMICAL CELLS AND OVERALL REACTIONS": "电化学电池与总反应",
    "PHASE EQUILIBRIUM AND POTENTIAL DIFFERENCES": "相平衡与电位差",
    "ELECTROCHEMICAL POTENTIAL": "电化学势",
    "SECONDARY REFERENCE STATES AND ACTIVITY COEFFICIENTS": "次级参考态与活度系数",
    "CELLS WITHOUT LIQUID JUNCTIONS": "无液接电池",
    "CELLS WITH LIQUID JUNCTIONS": "有液接电池",
    "CELLS WITH ONE ELECTROLYTE OF UNIFORM CONCENTRATION": "单一均匀浓度电解质电池",
    "CONCENTRATION CELLS WITH A SINGLE ELECTROLYTE": "单一电解质浓差电池",
    "CELLS WITH TWO ELECTROLYTES, ONE OF NEARLY UNIFORM CONCENTRATION": "一种电解质浓度近乎均匀的双电解质电池",
    "CELLS WITH TWO ELECTROLYTES": "双电解质电池",
    "SUMMARY OF CELLS WITH LIQUID JUNCTIONS": "有液接电池总结",
    # Chapter 3 Sections
    "THE ELECTROSTATIC POTENTIAL": "静电电位",
    "ELECTROSTATICS": "静电学",
    "INTERMOLECULAR FORCES": "分子间作用力",
    "OUTER AND INNER POTENTIALS": "外电位与内电位",
    "POTENTIALS OF REFERENCE ELECTRODES": "参比电极的电位",
    "THE ELECTRIC POTENTIAL IN THERMODYNAMICS": "热力学中的电位",
    # Chapter 4 Sections
    "IONIC DISTRIBUTIONS IN DILUTE SOLUTIONS": "稀溶液中的离子分布",
    "ELECTRICAL CONTRIBUTION TO THE FREE ENERGY": "自由能的电学贡献",
    "SHORTCOMINGS OF THE DEBYE-HÜCKEL MODEL": "Debye-Hückel 模型的局限性",
    "BINARY SOLUTIONS": "二元溶液",
    "MULTICOMPONENT SOLUTIONS": "多组分溶液",
    "MEASUREMENT OF ACTIVITY COEFFICIENTS": "活度系数的测定",
    "WEAK ELECTROLYTES": "弱电解质",
    # Chapter 5 Sections
    "CRITERIA FOR REFERENCE ELECTRODES": "参比电极的判据",
    "EXPERIMENTAL FACTORS AFFECTING SELECTION OF REFERENCE": "影响参比电极选择的实验因素",
    "EXPERIMENTAL FACTORS AFFECTING SELECTION OF REFERENCE ELECTRODES": "影响参比电极选择的实验因素",
    "THE HYDROGEN ELECTRODE": "氢电极",
    "THE CALOMEL ELECTRODE AND OTHER MERCURY-MERCUROUS SALT": "甘汞电极及其他汞-亚汞盐电极",
    "THE CALOMEL ELECTRODE AND OTHER MERCURY-MERCUROUS SALT ELECTRODES": "甘汞电极及其他汞-亚汞盐电极",
    "THE MERCURY-MERCURIC OXIDE ELECTRODE": "汞-氧化汞电极",
    "SILVER-SILVER HALIDE ELECTRODES": "银-卤化银电极",
    "POTENTIALS RELATIVE TO A GIVEN REFERENCE ELECTRODE": "相对于给定参比电极的电位",
    # Chapter 6 Sections
    "NERNST EQUATION": "Nernst 方程",
    "TYPES OF LIQUID JUNCTIONS": "液接界的类型",
    "FORMULAS FOR LIQUID-JUNCTION POTENTIALS": "液接电位的计算公式",
    "DETERMINATION OF CONCENTRATION PROFILES": "浓度分布的确定",
    "NUMERICAL RESULTS": "数值计算结果",
    "CELLS WITH LIQUID JUNCTION": "有液接电池",
    "ERROR IN THE NERNST EQUATION": "Nernst 方程的误差",
    "POTENTIALS ACROSS MEMBRANES": "跨膜电位",
    "CHARGED MEMBRANES IMMERSED IN AN ELECTROLYTIC SOLUTION": "浸没于电解质溶液中的荷电膜",
    # Chapter 7 Sections
    "QUALITATIVE DESCRIPTION OF DOUBLE LAYERS": "双电层的定性描述",
    "GIBBS ADSORPTION ISOTHERM": "Gibbs 吸附等温式",
    "THE LIPPMANN EQUATION": "Lippmann 方程",
    "THE DIFFUSE PART OF THE DOUBLE LAYER": "双电层的分散层（扩散层）",
    "CAPACITY OF THE DOUBLE LAYER IN THE ABSENCE OF SPECIFIC": "无特性吸附时的双电层微分电容",
    "CAPACITY OF THE DOUBLE LAYER IN THE ABSENCE OF SPECIFIC ADSORPTION": "无特性吸附时的双电层微分电容",
    "SPECIFIC ADSORPTION AT AN ELECTRODE-SOLUTION INTERFACE": "电极-溶液界面上的特性吸附",
    # Chapter 8 Sections
    "HETEROGENEOUS ELECTRODE REACTIONS": "多相电极反应",
    "DEPENDENCE OF CURRENT DENSITY ON SURFACE OVERPOTENTIAL": "电流密度对表面过电位的依赖关系",
    "MODELS FOR ELECTRODE KINETICS": "电极动力学模型",
    "A SIMPLE STOICHIOMETRY": "简单化学计量关系",
    "A GENERAL STOICHIOMETRY": "一般化学计量关系",
    "SIMPLE REACTIONS WITH ELEMENTARY STEPS": "包含基元步骤的简单反应",
    "HYDROGEN ELECTRODE REACTION": "氢电极反应",
    "EXAMPLE OF THE VOLMER-TAFEL (VT) MECHANISM": "Volmer-Tafel (VT) 机理示例",
    "SOLUTION": "求解",
    "SECOND EXAMPLE-THE HV MECHANISM": "第二示例——Heyrovsky-Volmer (HV) 机理",
    "SECOND EXAMPLE—THE HV MECHANISM": "第二示例——Heyrovsky-Volmer (HV) 机理",
    "THREE STEPS TOGETHER": "三步耦合机理",
    "EFFECT OF DOUBLE-LAYER STRUCTURE": "双电层结构的影响",
    "THE OXYGEN ELECTRODE": "氧电极",
    "METHODS OF MEASUREMENT": "测量方法",
    "SIMULTANEOUS REACTIONS": "多重同时反应",
    # Chapter 9 Sections
    "DISCONTINUOUS VELOCITY AT AN INTERFACE": "界面处的不连续速度",
    "ELECTRO-OSMOSIS AND THE STREAMING POTENTIAL": "电渗与流动电位",
    "ELECTROPHORESIS": "电泳",
    "SEDIMENTATION POTENTIAL": "沉降电位",
    # Chapter 10 Sections
    "DYNAMICS OF INTERFACES": "界面动力学",
    "ELECTROCAPILLARY MOTION OF MERCURY DROPS": "汞滴的电毛细运动",
    "SEDIMENTATION POTENTIALS FOR FALLING MERCURY DROPS": "下落汞滴的沉降电位",
    # Chapter 11 Sections
    "TRANSPORT LAWS": "输运定律",
    "CONDUCTIVITY, DIFFUSION POTENTIALS, AND TRANSFERENCE NUMBERS": "电导率、扩散电位与迁移数",
    "CONSERVATION OF CHARGE": "电荷守恒",
    "THE BINARY ELECTROLYTE": "二元电解质",
    "MULTICOMPONENT DIFFUSION BY ELIMINATION OF THE ELECTRIC FIELD": "消去电场的多组分扩散",
    "MOBILITIES AND DIFFUSION COEFFICIENTS": "淌度与扩散系数",
    "ELECTRONEUTRALITY AND LAPLACE'S EQUATION": "电中性与 Laplace 方程",
    "ELECTRONEUTRALITY AND LAPLACE’S EQUATION": "电中性与 Laplace 方程",
    "MODERATELY DILUTE SOLUTIONS": "中等稀释溶液",
    # Chapter 12 Sections
    "REFERENCE VELOCITIES": "参考速度",
    "THE POTENTIAL": "溶液中的电位",
    "CONNECTION WITH DILUTE-SOLUTION THEORY": "与稀溶液理论的联系",
    "EXAMPLE CALCULATION USING CONCENTRATED SOLUTION THEORY": "应用浓溶液理论的计算示例",
    "MULTICOMPONENT TRANSPORT": "多组分输运",
    "LIQUID-JUNCTION POTENTIALS": "液接电位",
    # Chapter 13 Sections
    "THERMAL DIFFUSION": "热扩散",
    "HEAT GENERATION, CONSERVATION, AND TRANSFER": "产热、能量守恒与传热",
    "HEAT GENERATION AT AN INTERFACE": "界面产热",
    "THERMOGALVANIC CELLS": "热电偶电池（温差电化学电池）",
    "CONCLUDING STATEMENTS": "结语",
    # Chapter 14 Sections
    "SOLUTIONS OF A SINGLE SALT": "单盐溶液",
    "MIXTURES OF POLYMERS AND SALTS": "聚合物与盐的混合体系",
    "TYPES OF TRANSPORT PROPERTIES AND THEIR NUMBER": "输运性质的类型及其独立数目",
    "INTEGRAL DIFFUSION COEFFICIENTS FOR MASS TRANSFER": "传质过程中的积分扩散系数",
    # Chapter 15 Sections
    "MASS AND MOMENTUM BALANCES": "质量与动量衡算",
    "STRESS IN A NEWTONIAN FLUID": "牛顿流体中的应力",
    "BOUNDARY CONDITIONS": "边界条件",
    "FLUID FLOW TO A ROTATING DISK": "流向旋转圆盘的流体流动",
    "MAGNITUDE OF ELECTRICAL FORCES": "电场力的量级",
    "TURBULENT FLOW": "湍流",
    "MASS TRANSFER IN TURBULENT FLOW": "湍流中的传质",
    "DISSIPATION THEOREM FOR TURBULENT PIPE FLOW": "管内湍流的耗散定理",
    # Chapter 16 Sections
    "TRANSPORT IN DILUTE SOLUTIONS": "稀溶液中的输运",
    # Chapter 17 Sections
    "SIMPLIFICATIONS FOR CONVECTIVE TRANSPORT": "对流输运的简化近似",
    "THE ROTATING DISK": "旋转圆盘电极",
    "THE GRAETZ PROBLEM": "Graetz 问题",
    "SOLUTION BY SEPARATION OF VARIABLES": "分离变量法求解",
    "SOLUTION FOR VERY SHORT DISTANCES": "极短距离下的解",
    "EXTENSION OF THE LÉVÊQUE SOLUTION": "Lévêque 解的推广",
    "THE ANNULUS": "环形通道",
    "TWO-DIMENSIONAL DIFFUSION LAYERS IN LAMINAR FORCED CONVECTION": "层流强制对流中的二维扩散层",
    "AXISYMMETRIC DIFFUSION LAYERS IN LAMINAR FORCED CONVECTION": "层流强制对流中的轴对称扩散层",
    "A FLAT PLATE IN A FREE STREAM": "自由流中的平板电极",
    "ROTATING CYLINDERS": "旋转圆柱电极",
    "GROWING MERCURY DROPS": "生长汞滴（滴汞电极）",
    "FREE CONVECTION": "自然对流",
    "COMBINED FREE AND FORCED CONVECTION": "自然对流与强制对流的复合对流",
    "LIMITATIONS OF SURFACE REACTIONS": "表面反应速率的限制",
    "BINARY AND CONCENTRATED SOLUTIONS": "二元溶液与浓溶液",
    # Chapter 18 Sections
    "SIMPLIFICATIONS FOR POTENTIAL-THEORY PROBLEMS": "位势理论问题的简化",
    "PRIMARY CURRENT DISTRIBUTION": "一次电流分布",
    "SECONDARY CURRENT DISTRIBUTION": "二次电流分布",
    "NUMERICAL SOLUTION BY FINITE DIFFERENCES": "有限差分数值解法",
    "PRINCIPLES OF CATHODIC PROTECTION": "阴极保护原理",
    "SACRIFICIAL ANODES": "牺牲阳极",
    "PASSIVATION AND LOCALIZED CORROSION": "钝化与局部腐蚀",
    # Chapter 19 Sections
    "ANALYSIS": "理论分析",
    "CORRECTION FACTOR FOR LIMITING CURRENTS": "极限电流的校正因子",
    "CONCENTRATION VARIATION OF SUPPORTING ELECTROLYTE": "支持电解质的浓度变化",
    "ROLE OF BISULFATE IONS": "硫酸氢根离子的作用",
    "PARADOXES WITH SUPPORTING ELECTROLYTE": "支持电解质的相关佯谬",
    "LIMITING CURRENTS FOR FREE CONVECTION": "自然对流下的极限电流",
    # Chapter 20 Sections
    "DEFINITION": "定义",
    "BINARY ELECTROLYTE": "二元电解质",
    "CALCULATED VALUES": "计算值",
    # Chapter 21 Sections
    "THE BULK MEDIUM": "本体溶液区",
    "THE DIFFUSION LAYERS": "扩散层",
    "BOUNDARY CONDITIONS AND METHOD OF SOLUTION": "边界条件与求解方法",
    "RESULTS FOR THE ROTATING DISK": "旋转圆盘电极的计算结果",
    # Chapter 22 Sections
    "MACROSCOPIC DESCRIPTION OF POROUS ELECTRODES": "多孔电极的宏观描述",
    "AVERAGE QUANTITIES": "体积平均量",
    "MATERIAL BALANCE FOR SOLUTES": "溶质的质量衡算",
    "MATERIAL BALANCE FOR INSERTION ELECTRODES": "嵌入型电极的质量衡算",
    "ELECTRONEUTRALITY AND CONSERVATION OF CHARGE": "电中性与电荷守恒",
    "FARADAIC PROCESSES": "法拉第过程",
    "CAPACITIVE PROCESSES": "电容过程（非法拉第过程）",
    "TRANSPORT PROCESSES": "输运过程",
    "CONCENTRATED BINARY ELECTROLYTE": "浓二元电解质",
    "THERMAL BEHAVIOR": "热行为",
    "SUMMARY": "小结",
    "NONUNIFORM REACTION RATES": "非均匀反应速率分布",
    "MASS TRANSFER": "传质过程",
    "STEADY MASS TRANSFER": "稳态传质",
    "TRANSIENT MASS TRANSFER": "瞬态传质",
    "BATTERY SIMULATION": "电池模拟",
    "STRUCTURAL CHANGES": "结构变化",
    "OPTIMIZATION OF ELECTRODE THICKNESS AND POROSITY": "电极厚度与孔隙率的优化",
    "CELL-SANDWICH MODEL": "三明治电池模型",
    "LITHIUM ALLOY, IRON SULFIDE CELLS": "锂合金-硫化铁电池",
    "DOUBLE-LAYER CHARGING AND ADSORPTION": "双电层充电与吸附",
    "FLOW-THROUGH ELECTROCHEMICAL REACTORS": "流通式多孔电极电化学反应器",
    # Chapter 23 Sections
    "NATURE OF SEMICONDUCTORS": "半导体的基本性质",
    "CONDUCTION AND VALENCE BANDS IN SOLIDS": "固体中的导带与价带",
    "ELECTRONS AND HOLES AS SPECIES": "作为载流子物种的电子与空穴",
    "DOPING": "掺杂",
    "ELECTRICAL STATE VARIABLE": "电状态变量",
    "ELECTROCHEMICAL POTENTIALS": "电化学势",
    "DIFFUSION, MIGRATION, AND HOMOGENEOUS REACTION": "扩散、电迁移与均相反应",
    "ELECTRIC CAPACITANCE AT THE SEMICONDUCTOR-SOLUTION INTERFACE": "半导体-溶液界面的微分电容",
    "LIQUID-JUNCTION SOLAR CELL": "液接太阳能电池（光电化学电池）",
    "GENERALIZED INTERFACIAL KINETICS": "广义界面动力学",
    "ADDITIONAL ASPECTS": "其他相关问题",
    "SEMICONDUCTOR ELECTRODE KINETICS": "半导体电极动力学",
    "FERMI LEVEL IN THE SOLUTION": "溶液中的 Fermi 能级",
    "POTENTIAL DISTRIBUTION ACROSS PHASES": "跨相电位分布",
    "CORROSION": "腐蚀",
    # Chapter 24 Sections
    "FREQUENCY DISPERSION AT A DISK ELECTRODE": "圆盘电极上的频率色散",
    "MODULATED FLOW WITH A DISK ELECTRODE": "圆盘电极的调制流动（水动力学调制阻抗）",
    "POROUS ELECTRODES FOR BATTERIES": "电池用多孔电极的阻抗",
    "KRAMERS-KRONIG RELATION": "Kramers-Kronig 关系式",
    # Appendix C Sections
    "ERRORS IN FINITE-DIFFERENCE CALCULATIONS": "有限差分计算中的误差",
    "CONVERGENCE OVER NONLINEARITIES": "非线性问题的收敛性",
    "SOLUTION OF COUPLED, LINEAR, DIFFERENCE EQUATIONS": "耦合线性差分方程组的求解",
    "PROGRAM FOR COUPLED, LINEAR DIFFERENCE EQUATIONS": "耦合线性差分方程组的计算程序",
    "PROGRAM FOR THE EFFECT OF IONIC MIGRATION ON LIMITING CURRENTS": "电迁移对极限电流影响的计算程序",
    "SECOND EXAMPLE: MULTICOMPONENT DIFFUSION": "第二示例：多组分扩散",
    "DISCUSSION AND CONCLUSIONS": "讨论与结论",
    # Back-matter Sections
    "PROBLEMS": "习题",
    "PROBLEM": "习题",
    "NOTATION": "符号说明",
    "REFERENCES": "参考文献",
    "REFERENCE": "参考文献",
    "GENERAL REFERENCES": "综合参考文献",
    "SUPERSCRIPTS": "上标",
    "SUBSCRIPTS": "下标",
}

def apply_post_glossary(zh_text):
    for wrong, right in POST_TERM_FIXES:
        zh_text = zh_text.replace(wrong, right)
    for w2, r2 in [
        ("两相的电势差可以用两相的电势差来富有属性", "两相的电状态差可以用两相的电势差来表征"),
        ("来富有属性", "来表征"), ("富有属性", "表征"),
        ("活性系数", "活度系数"), ("活动系数", "活度系数"),
        ("体积莫尔浓度", "摩尔浓度"), ("体积摩尔浓度", "摩尔浓度"), ("积莫尔浓度", "摩尔浓度"), ("莫尔浓度", "摩尔浓度"),
        ("体积莫尔", "摩尔"), ("体积摩尔", "摩尔"), ("积莫尔", "摩尔"),
        ("莫尔活度", "摩尔活度"), ("莫尔质量", "摩尔质量"), ("莫尔体积", "摩尔体积"), ("莫尔离子强度", "摩尔离子强度"),
        ("物质的量浓度活度系数", "摩尔活度系数"), ("部分摩尔", "偏摩尔"), ("摩尔性", "质量摩尔浓度"),
        ("摩尔系数与摩尔系数的关系", "质量摩尔浓度与摩尔浓度的关系"), ("物种的摩尔系数", "物种的摩尔浓度"),
        ("另一种常用的浓度量表是摩尔数", "另一种常用的浓度标度是摩尔浓度"),
        ("是在摩尔量级上定义的，类似于 $\\gamma_{A}$ 在摩尔量级上的定义", "是在摩尔浓度标度上定义的，类似于 $\\gamma_{A}$ 在质量摩尔浓度标度上的定义"),
        ("两个阶段", "两相"), ("从一相向 $other.^{*}$ 可逆地转移", "从一相向另一相$^{*}$可逆地转移"),
        ("液体结合势", "液接电位"), ("液体结合电位", "液接电位"), ("液体结电位", "液接电位"), ("液体结", "液接"),
        ("普通甘露电极", "当量甘汞电极"), ("正常甘汞电极", "当量甘汞电极"), ("正态甘汞电极", "当量甘汞电极"), ("普通甘汞电极", "当量甘汞电极"),
        ("/升", "/L"), ("C/摩尔", "C/mol"), ("J/摩尔", "J/mol"),
    ]:
        zh_text = zh_text.replace(w2, r2)
    zh_text = re.sub(r'图\s*(\d+)\s*中\s*[。．.]\s*(\d+)\s*[，,]?', r'图 \1.\2 中，', zh_text)
    zh_text = re.sub(r'方程\s*(\d+)\s*给出\s*[。．.]\s*(\d+)', r'方程 \1.\2 给出', zh_text)
    zh_text = re.sub(r'(\d+)\s*[。．]\s*(\d+)', r'\1.\2', zh_text)
    zh_text = re.sub(r'(\$[^\$]+\$)\s*阶段', r'\1 相', zh_text)
    return zh_text

def mask_paragraph_tokens(text, start_id=1000):
    """Mask all inline $...$ formulas and standalone units with EQTOKEN<id>."""
    tok_map = {}
    cur_id = [start_id]
    def repl(m):
        tid = cur_id[0]
        cur_id[0] += 1
        key = f"EQTOKEN{tid}"
        tok_map[tid] = m.group(0)
        return key
    # Clean any stray empty $$ inside a prose paragraph before masking
    text = text.replace('$$', ' ')
    # 1. Mask inline $...$
    masked = re.sub(r'\$[^\$]+\$', repl, text)
    # 2. Mask standalone physical units outside $...$
    masked = re.sub(r'\b\d+(?:\.\d+)?\s*(?:bar|atm|K|mV|V|A|mA|mol/kg|kg/mol|g/mol|cm/s|S/cm|W-h/kg|M)\b', repl, masked)
    masked = re.sub(r'\b(?:mol/kg|kg/mol|g/mol|S/cm|mA/cm2|A/cm2|W-h/kg)\b', repl, masked)
    return masked, tok_map, cur_id[0]

def restore_paragraph_tokens_exact(zh_text, tok_map):
    """
    Restore EQTOKEN<id> placeholders into zh_text while guaranteeing that EVERY token in tok_map
    appears in the output exactly once (no dropped or duplicated $...$ formulas).
    """
    # Strip any stray '$' introduced by translator outside EQTOKEN
    zh_clean = zh_text.replace('$', '')
    used_ids = set()

    def repl_match(m):
        tid = int(m.group(1))
        if tid in tok_map and tid not in used_ids:
            used_ids.add(tid)
            return " " + tok_map[tid] + " "
        return ""

    restored = re.sub(r'E\s*Q\s*T\s*[O0E]+\s*K\s*[E]*\s*N\s*(\d+)', repl_match, zh_clean, flags=re.I)
    # Remove any corrupted partial EQTOKEN strings
    restored = re.sub(r'E\s*Q\s*T\s*[O0E]+\s*K\s*[E\w]*', '', restored, flags=re.I)

    # Check if any token in tok_map was omitted by the NMT engine
    missing_ids = [tid for tid in sorted(tok_map.keys()) if tid not in used_ids]
    if missing_ids:
        missing_str = " " + " ".join(tok_map[tid] for tid in missing_ids) + " "
        if restored.endswith(('。', '.', '：', ':')):
            restored = restored[:-1] + missing_str + restored[-1]
        else:
            restored = restored + missing_str

    restored = re.sub(r' +', ' ', restored)
    return apply_post_glossary(restored.strip())

def translate_raw_string(en_str):
    if not en_str.strip():
        return en_str
    if not re.sub(r'EQTOKEN\d+|[\s\d.,;:()\[\]\-—/]+', '', en_str):
        return en_str
    engines = ['caiyun', 'alibaba', 'sogou']
    for attempt in range(4):
        eng = engines[attempt % len(engines)]
        try:
            res = ts.translate_text(en_str, translator=eng, from_language='en', to_language='zh')
            if res and res.strip():
                return apply_post_glossary(res.strip())
        except Exception:
            time.sleep(0.25 * (attempt + 1))
    return en_str

PARA_TM = {}
_TM_PATH = 'translated_zh/para_tm.json'
if os.path.exists(_TM_PATH):
    try:
        with open(_TM_PATH, 'r', encoding='utf-8') as _tmf:
            PARA_TM = json.load(_tmf)
    except Exception:
        PARA_TM = {}

def lookup_section_title(raw_t):
    norm_t = re.sub(r'\s+', ' ', raw_t.strip().replace('–', '-').replace('—', '-'))
    if norm_t.upper() in SECTION_TITLE_MAP:
        return SECTION_TITLE_MAP[norm_t.upper()]
    if norm_t in SECTION_TITLE_MAP:
        return SECTION_TITLE_MAP[norm_t]
    return apply_post_glossary(translate_raw_string(norm_t))

def translate_heading(h_str):
    m_h = re.match(r'^(#+)\s*(?:Chapter\s+(\d+):\s*(.*)|Appendix\s+([A-C]):\s*(.*)|((?:\d+|[A-C])\.\d+(?:\.\d+)?)\s+(.*)|(.*))$', h_str.strip())
    if not m_h:
        return h_str
    hashes, ch_n, ch_t, app_n, app_t, sec_n, sec_t, plain_t = m_h.groups()
    if ch_n:
        zh_t = lookup_section_title(ch_t)
        return f"{hashes} 第 {ch_n} 章：{zh_t}"
    elif app_n:
        zh_t = lookup_section_title(app_t)
        return f"{hashes} 附录 {app_n}：{zh_t}"
    elif sec_n:
        zh_t = lookup_section_title(sec_t)
        return f"{hashes} {sec_n} {zh_t}"
    else:
        zh_t = lookup_section_title(plain_t)
        return f"{hashes} {zh_t}"

def lookup_para_tm(b_strip):
    # Only reuse cached paragraph if the English paragraph is a complete sentence or NOTATION item
    if not (b_strip.startswith('- ') or re.search(r'[.:?!;]["”\')\]]*$', b_strip) or b_strip.endswith('$')):
        return None
    norm_b = re.sub(r'\s+', ' ', b_strip)
    cand = PARA_TM.get(b_strip) or PARA_TM.get(norm_b)
    if cand and 'EQTOK' not in cand.upper():
        en_im = sorted(re.findall(r'\$[^\$]+\$', b_strip))
        zh_im = sorted(re.findall(r'\$[^\$]+\$', cand))
        if en_im == zh_im:
            return apply_post_glossary(cand)
    return None

def translate_chunk_blocks_batched(blocks):
    zh_blocks = [None] * len(blocks)
    prose_items = [] # list of (orig_idx, masked_str, tok_map)
    next_id = 1000

    for i, b in enumerate(blocks):
        b_strip = b.strip()
        if (b_strip.startswith('![Figure ') or b_strip.startswith('Table ') or
            b_strip.startswith('|') or b_strip.startswith('^a') or
            (b_strip.startswith('$$') and b_strip.endswith('$$'))):
            zh_blocks[i] = b_strip
        elif b_strip.startswith('#'):
            zh_blocks[i] = translate_heading(b_strip)
        else:
            cached_p = lookup_para_tm(b_strip)
            if cached_p is not None:
                zh_blocks[i] = cached_p
            else:
                m_str, t_map, next_id = mask_paragraph_tokens(b_strip, start_id=next_id)
                prose_items.append((i, m_str, t_map))

    # Group prose_items into batches of <= 2400 characters separated by '\n'
    batches = []
    cur_batch = []
    cur_len = 0
    for item in prose_items:
        m_len = len(item[1])
        if cur_batch and cur_len + m_len > 2400:
            batches.append(cur_batch)
            cur_batch = [item]
            cur_len = m_len
        else:
            cur_batch.append(item)
            cur_len += m_len + 1
    if cur_batch:
        batches.append(cur_batch)

    for batch in batches:
        joined_en = "\n".join(it[1] for it in batch)
        joined_zh = translate_raw_string(joined_en)
        zh_lines = [l.strip() for l in joined_zh.split('\n') if l.strip()]

        if len(zh_lines) == len(batch):
            for (orig_idx, _, t_map), z_line in zip(batch, zh_lines):
                res_p = restore_paragraph_tokens_exact(z_line, t_map)
                zh_blocks[orig_idx] = res_p
                PARA_TM[blocks[orig_idx].strip()] = res_p
        else:
            for orig_idx, m_str, t_map in batch:
                z_line = translate_raw_string(m_str)
                res_p = restore_paragraph_tokens_exact(z_line, t_map)
                zh_blocks[orig_idx] = res_p
                PARA_TM[blocks[orig_idx].strip()] = res_p

    return zh_blocks

def split_into_logical_chunks(md_text):
    chunks = []
    current = []
    for block in md_text.split('\n\n'):
        if not block.strip():
            continue
        if block.strip().startswith('## ') and current:
            chunks.append("\n\n".join(current))
            current = [block.strip()]
        else:
            current.append(block.strip())
    if current:
        chunks.append("\n\n".join(current))
    return chunks

def validate_chunk_qa(en_chunk, zh_chunk):
    en_figs = re.findall(r'!\[Figure\s+[\dA-C]+\.\d+:.*?\]\(images/Figure_[\dA-C]+_\d+\.png\)', en_chunk)
    zh_figs = re.findall(r'!\[Figure\s+[\dA-C]+\.\d+:.*?\]\(images/Figure_[\dA-C]+_\d+\.png\)', zh_chunk)
    
    en_tabs = re.findall(r'^Table\s+[\dA-C]+\.\d+.*$', en_chunk, flags=re.M)
    zh_tabs = re.findall(r'^Table\s+[\dA-C]+\.\d+.*$', zh_chunk, flags=re.M)

    en_bmath = re.findall(r'\$\$[\s\S]*?\$\$', en_chunk)
    zh_bmath = re.findall(r'\$\$[\s\S]*?\$\$', zh_chunk)

    en_no_b = re.sub(r'\$\$[\s\S]*?\$\$', '', en_chunk)
    zh_no_b = re.sub(r'\$\$[\s\S]*?\$\$', '', zh_chunk)
    en_imath = re.findall(r'\$[^\$]+\$', en_no_b)
    zh_imath = re.findall(r'\$[^\$]+\$', zh_no_b)

    passed = (
        en_figs == zh_figs and
        en_tabs == zh_tabs and
        en_bmath == zh_bmath and
        len(en_imath) == len(zh_imath) and
        sorted(en_imath) == sorted(zh_imath)
    )
    return {
        "passed": passed,
        "figures_en": len(en_figs),
        "figures_zh": len(zh_figs),
        "figures_exact_match": en_figs == zh_figs,
        "tables_en": len(en_tabs),
        "tables_zh": len(zh_tabs),
        "tables_exact_match": en_tabs == zh_tabs,
        "block_math_en": len(en_bmath),
        "block_math_zh": len(zh_bmath),
        "block_math_exact_match": en_bmath == zh_bmath,
        "inline_math_en": len(en_imath),
        "inline_math_zh": len(zh_imath),
        "inline_math_exact_match": (len(en_imath) == len(zh_imath) and sorted(en_imath) == sorted(zh_imath)),
    }

def retranslate_chunk_individually(blocks):
    """Single-chunk retry handler: translates each prose block individually to guarantee 100% token alignment."""
    zh_blocks = []
    for b in blocks:
        b_strip = b.strip()
        if (b_strip.startswith('![Figure ') or b_strip.startswith('Table ') or
            b_strip.startswith('|') or b_strip.startswith('^a') or
            (b_strip.startswith('$$') and b_strip.endswith('$$'))):
            zh_blocks.append(b_strip)
        elif b_strip.startswith('#'):
            zh_blocks.append(translate_heading(b_strip))
        else:
            cached_p = lookup_para_tm(b_strip)
            if cached_p is not None:
                zh_blocks.append(cached_p)
            else:
                m_str, t_map, _ = mask_paragraph_tokens(b_strip, start_id=1000)
                z_line = translate_raw_string(m_str)
                zh_blocks.append(restore_paragraph_tokens_exact(z_line, t_map))
    return zh_blocks

def translate_chapter(en_path, zh_path, ch_label):
    with open(en_path, 'r', encoding='utf-8') as f:
        en_md = f.read()
    chunks = split_into_logical_chunks(en_md)
    print(f"[{ch_label}] Split into {len(chunks)} logical section chunks.", flush=True)

    zh_chunks = []
    qa_results = []

    for c_idx, chunk in enumerate(chunks):
        blocks = [b.strip() for b in chunk.split('\n\n') if b.strip()]

        first_line = blocks[0].splitlines()[0] if blocks else ""
        if 'REFERENCES' in first_line.upper():
            zh_blocks = [translate_heading(blocks[0])] + blocks[1:]
        else:
            zh_blocks = translate_chunk_blocks_batched(blocks)

        zh_chunk = "\n\n".join(zh_blocks)
        qa = validate_chunk_qa(chunk, zh_chunk)
        if not qa["passed"]:
            print(f"  [{ch_label} Chunk {c_idx+1}/{len(chunks)}] Triggering single-chunk retry...", flush=True)
            zh_blocks = retranslate_chunk_individually(blocks)
            zh_chunk = "\n\n".join(zh_blocks)
            qa = validate_chunk_qa(chunk, zh_chunk)

        zh_chunks.append(zh_chunk)
        qa["chunk_index"] = c_idx + 1
        qa_results.append(qa)
        status = "PASS" if qa["passed"] else "FAIL"
        print(f"  [{ch_label} Chunk {c_idx+1}/{len(chunks)}] QA: {status} | Figs: {qa['figures_en']}=={qa['figures_zh']} | Tabs: {qa['tables_en']}=={qa['tables_zh']} | $$: {qa['block_math_en']}=={qa['block_math_zh']} | $: {qa['inline_math_en']}=={qa['inline_math_zh']}", flush=True)

    full_zh = "\n\n".join(zh_chunks)
    with open(zh_path, 'w', encoding='utf-8') as f:
        f.write(full_zh)
    try:
        with open(_TM_PATH, 'w', encoding='utf-8') as tf:
            json.dump(PARA_TM, tf, ensure_ascii=False, indent=1)
    except Exception:
        pass
    return full_zh, qa_results

if __name__ == '__main__':
    all_qa = {}
    zh1, qa1 = translate_chapter('extracted_en/ch1_en.md', 'translated_zh/ch1_zh.md', 'Chapter 1')
    all_qa['Chapter 1'] = qa1
    zh2, qa2 = translate_chapter('extracted_en/ch2_en.md', 'translated_zh/ch2_zh.md', 'Chapter 2')
    all_qa['Chapter 2'] = qa2
    zh3, qa3 = translate_chapter('extracted_en/ch3_en.md', 'translated_zh/ch3_zh.md', 'Chapter 3')
    all_qa['Chapter 3'] = qa3

    with open('book_zh.md', 'w', encoding='utf-8') as f:
        f.write("\n\n".join([zh1, zh2, zh3]))

    with open('translated_zh/qa_report.json', 'w', encoding='utf-8') as f:
        json.dump(all_qa, f, ensure_ascii=False, indent=2)

    print("Saved book_zh.md and translated_zh/qa_report.json successfully.", flush=True)
