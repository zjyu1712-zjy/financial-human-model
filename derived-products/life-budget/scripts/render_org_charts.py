#!/usr/bin/env python3
"""Render high-DPI publication-grade org chart & partner collaboration flowchart for 本余."""
import os
import subprocess
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"
SCRATCH = Path("/tmp/benyu_render_tmp/org_charts")
SCRATCH.mkdir(parents=True, exist_ok=True)
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

ORG_HTML = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8" />
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  html, body {
    width: 1120px;
    height: 626px;
    background: #FFFFFF;
    font-family: "PingFang SC", "Hiragino Sans GB", "Heiti SC", "Microsoft YaHei", sans-serif;
    overflow: hidden;
  }
  .wrap {
    width: 1120px;
    height: 626px;
    padding: 18px 28px;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
  }
  svg {
    width: 1064px;
    height: 590px;
    display: block;
  }
</style>
</head>
<body>
<div class="wrap">
  <svg viewBox="0 0 1064 590" xmlns="http://www.w3.org/2000/svg">
    <defs>
      <marker id="arrow" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">
        <path d="M 0 1 L 9 5 L 0 9 z" fill="#222222"/>
      </marker>
    </defs>

    <!-- Subtle background frame -->
    <rect x="2" y="2" width="1060" height="586" rx="6" fill="#FFFFFF" stroke="#E5E9F0" stroke-width="1"/>

    <!-- Tier 1: 股东会 (Deep Crimson matching exemplar) -->
    <rect x="422" y="22" width="220" height="50" rx="2" fill="#8B1E28"/>
    <text x="532" y="54" text-anchor="middle" fill="#FFFFFF" font-size="20" font-weight="600" letter-spacing="3">股东会</text>

    <!-- Arrow Tier 1 -> Tier 2 -->
    <line x1="532" y1="72" x2="532" y2="106" stroke="#222222" stroke-width="2" marker-end="url(#arrow)"/>

    <!-- Tier 2: 董事会（核心决策层） -->
    <rect x="402" y="110" width="260" height="50" rx="2" fill="#4B798E"/>
    <text x="532" y="142" text-anchor="middle" fill="#FFFFFF" font-size="18.5" font-weight="600" letter-spacing="1">董事会（核心决策层）</text>

    <!-- Branch Tier 2 -> Tier 3 Left & Right -->
    <line x1="532" y1="160" x2="532" y2="188" stroke="#222222" stroke-width="2"/>
    <line x1="366" y1="188" x2="900" y2="188" stroke="#222222" stroke-width="2"/>
    <line x1="366" y1="188" x2="366" y2="216" stroke="#222222" stroke-width="2" marker-end="url(#arrow)"/>
    <line x1="900" y1="188" x2="900" y2="216" stroke="#222222" stroke-width="2" marker-end="url(#arrow)"/>

    <!-- Tier 3 Left: 经营管理层（CEO·CTO·COO·CFO） -->
    <rect x="196" y="220" width="340" height="56" rx="2" fill="#4B798E"/>
    <text x="366" y="245" text-anchor="middle" fill="#FFFFFF" font-size="18" font-weight="600" letter-spacing="1">经营管理团队</text>
    <text x="366" y="266" text-anchor="middle" fill="#E6F1F6" font-size="13" font-weight="500" letter-spacing="0.5">CEO · CTO · COO · CFO 协同统筹</text>

    <!-- Tier 3 Right: 监事会与合规风控委 -->
    <rect x="780" y="220" width="240" height="56" rx="2" fill="#4B798E"/>
    <text x="900" y="245" text-anchor="middle" fill="#FFFFFF" font-size="17.5" font-weight="600" letter-spacing="1">监事会与合规风控委</text>
    <text x="900" y="266" text-anchor="middle" fill="#E6F1F6" font-size="12.5" font-weight="500">财务内控 · 隐私安全 · 合规审查</text>

    <!-- Distribution bus from 经营管理团队 to 7 departments -->
    <line x1="366" y1="276" x2="366" y2="306" stroke="#222222" stroke-width="2"/>
    <line x1="90" y1="306" x2="642" y2="306" stroke="#222222" stroke-width="2"/>

    <!-- Exec role grouping subtle labels above bus -->
    <text x="90" y="298" text-anchor="middle" fill="#4B798E" font-size="11.5" font-weight="600">CEO 分管</text>
    <text x="228" y="298" text-anchor="middle" fill="#4B798E" font-size="11.5" font-weight="600">CTO 分管</text>
    <text x="458" y="298" text-anchor="middle" fill="#4B798E" font-size="11.5" font-weight="600">COO 分管</text>
    <text x="642" y="298" text-anchor="middle" fill="#4B798E" font-size="11.5" font-weight="600">CFO 分管</text>

    <!-- 7 Department Vertical Bars: x centers = 90, 182, 274, 366, 458, 550, 642 (step 92) -->
    <!-- Bar 1: 产品策划部 -->
    <line x1="90" y1="306" x2="90" y2="334" stroke="#222222" stroke-width="2" marker-end="url(#arrow)"/>
    <rect x="64" y="338" width="52" height="196" rx="2" fill="#D5D9E3"/>
    <text x="90" y="436" text-anchor="middle" dominant-baseline="central" fill="#232B38" font-size="17" font-weight="600" writing-mode="tb" glyph-orientation-vertical="0" letter-spacing="4">产品策划部</text>
    <line x1="90" y1="534" x2="90" y2="564" stroke="#222222" stroke-width="2"/>

    <!-- Bar 2: 算法研发部 -->
    <line x1="182" y1="306" x2="182" y2="334" stroke="#222222" stroke-width="2" marker-end="url(#arrow)"/>
    <rect x="156" y="338" width="52" height="196" rx="2" fill="#D5D9E3"/>
    <text x="182" y="436" text-anchor="middle" dominant-baseline="central" fill="#232B38" font-size="17" font-weight="600" writing-mode="tb" glyph-orientation-vertical="0" letter-spacing="4">算法研发部</text>
    <line x1="182" y1="534" x2="182" y2="564" stroke="#222222" stroke-width="2"/>

    <!-- Bar 3: 数据研究部 -->
    <line x1="274" y1="306" x2="274" y2="334" stroke="#222222" stroke-width="2" marker-end="url(#arrow)"/>
    <rect x="248" y="338" width="52" height="196" rx="2" fill="#D5D9E3"/>
    <text x="274" y="436" text-anchor="middle" dominant-baseline="central" fill="#232B38" font-size="17" font-weight="600" writing-mode="tb" glyph-orientation-vertical="0" letter-spacing="4">数据研究部</text>
    <line x1="274" y1="534" x2="274" y2="564" stroke="#222222" stroke-width="2"/>

    <!-- Bar 4: 视觉交互部 -->
    <line x1="366" y1="306" x2="366" y2="334" stroke="#222222" stroke-width="2" marker-end="url(#arrow)"/>
    <rect x="340" y="338" width="52" height="196" rx="2" fill="#D5D9E3"/>
    <text x="366" y="436" text-anchor="middle" dominant-baseline="central" fill="#232B38" font-size="17" font-weight="600" writing-mode="tb" glyph-orientation-vertical="0" letter-spacing="4">视觉交互部</text>
    <line x1="366" y1="534" x2="366" y2="564" stroke="#222222" stroke-width="2"/>

    <!-- Bar 5: 市场增长部 -->
    <line x1="458" y1="306" x2="458" y2="334" stroke="#222222" stroke-width="2" marker-end="url(#arrow)"/>
    <rect x="432" y="338" width="52" height="196" rx="2" fill="#D5D9E3"/>
    <text x="458" y="436" text-anchor="middle" dominant-baseline="central" fill="#232B38" font-size="17" font-weight="600" writing-mode="tb" glyph-orientation-vertical="0" letter-spacing="4">市场增长部</text>
    <line x1="458" y1="534" x2="458" y2="564" stroke="#222222" stroke-width="2"/>

    <!-- Bar 6: 用户运营部 -->
    <line x1="550" y1="306" x2="550" y2="334" stroke="#222222" stroke-width="2" marker-end="url(#arrow)"/>
    <rect x="524" y="338" width="52" height="196" rx="2" fill="#D5D9E3"/>
    <text x="550" y="436" text-anchor="middle" dominant-baseline="central" fill="#232B38" font-size="17" font-weight="600" writing-mode="tb" glyph-orientation-vertical="0" letter-spacing="4">用户运营部</text>
    <line x1="550" y1="534" x2="550" y2="564" stroke="#222222" stroke-width="2"/>

    <!-- Bar 7: 财务合规部 -->
    <line x1="642" y1="306" x2="642" y2="334" stroke="#222222" stroke-width="2" marker-end="url(#arrow)"/>
    <rect x="616" y="338" width="52" height="196" rx="2" fill="#D5D9E3"/>
    <text x="642" y="436" text-anchor="middle" dominant-baseline="central" fill="#232B38" font-size="17" font-weight="600" writing-mode="tb" glyph-orientation-vertical="0" letter-spacing="4">财务合规部</text>
    <line x1="642" y1="534" x2="642" y2="564" stroke="#222222" stroke-width="2"/>

    <!-- Bottom supervision bus returning up to 监事会与合规风控委 -->
    <line x1="90" y1="564" x2="900" y2="564" stroke="#222222" stroke-width="2"/>
    <line x1="900" y1="564" x2="900" y2="280" stroke="#222222" stroke-width="2" marker-end="url(#arrow)"/>

    <!-- Supervision label right on the return path (exact exemplar style!) -->
    <rect x="822" y="410" width="156" height="38" rx="4" fill="#FFFFFF"/>
    <text x="900" y="435" text-anchor="middle" fill="#1F2937" font-size="18.5" font-weight="700" letter-spacing="2">受其监督管理</text>
  </svg>
</div>
</body>
</html>
"""

ECO_HTML = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8" />
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  html, body {
    width: 1120px;
    height: 526px;
    background: #FFFFFF;
    font-family: "PingFang SC", "Hiragino Sans GB", "Heiti SC", "Microsoft YaHei", sans-serif;
    overflow: hidden;
  }
  .wrap {
    width: 1120px;
    height: 526px;
    padding: 18px 24px;
    display: flex;
    align-items: center;
    justify-content: center;
  }
  svg { width: 1072px; height: 490px; display: block; }
</style>
</head>
<body>
<div class="wrap">
  <svg viewBox="0 0 1072 490" xmlns="http://www.w3.org/2000/svg">
    <defs>
      <marker id="arr-teal" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="8" markerHeight="8" orient="auto">
        <path d="M 0 1 L 9 5 L 0 9 z" fill="#4B798E"/>
      </marker>
      <marker id="arr-red" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="8" markerHeight="8" orient="auto">
        <path d="M 0 1 L 9 5 L 0 9 z" fill="#8B1E28"/>
      </marker>
    </defs>

    <!-- Outer clean border -->
    <rect x="2" y="2" width="1068" height="486" rx="6" fill="#FFFFFF" stroke="#E5E9F0" stroke-width="1"/>

    <!-- Top Core Hub Bar (clean single-line title, no subtitle) -->
    <rect x="30" y="20" width="1012" height="50" rx="4" fill="#8B1E28"/>
    <text x="536" y="52" text-anchor="middle" fill="#FFFFFF" font-size="19" font-weight="700" letter-spacing="1.5">《本余》平台核心运营主体（产品研发 · 四层决策引擎 · 隐私合规中枢）</text>

    <!-- Three vertical arrows down from hub to 3 stage cards -->
    <line x1="184" y1="70" x2="184" y2="106" stroke="#8B1E28" stroke-width="2.2" marker-end="url(#arr-red)"/>
    <line x1="536" y1="70" x2="536" y2="106" stroke="#8B1E28" stroke-width="2.2" marker-end="url(#arr-red)"/>
    <line x1="888" y1="70" x2="888" y2="106" stroke="#8B1E28" stroke-width="2.2" marker-end="url(#arr-red)"/>

    <!-- ==================== STAGE 1 ==================== -->
    <rect x="30" y="110" width="308" height="354" rx="5" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="30" y="110" width="308" height="48" rx="5" fill="#4B798E"/>
    <rect x="30" y="146" width="308" height="12" fill="#4B798E"/>
    <text x="184" y="131" text-anchor="middle" fill="#FFFFFF" font-size="15.5" font-weight="700">阶段一 · 训练与实证底座</text>
    <text x="184" y="150" text-anchor="middle" fill="#E0EFF5" font-size="12">2027 年（首期验证期 · 必备落地）</text>

    <!-- Stage 1 Items -->
    <rect x="46" y="174" width="276" height="72" rx="4" fill="#FFFFFF" stroke="#D5D9E3" stroke-width="1.2"/>
    <text x="60" y="196" fill="#1E293B" font-size="14" font-weight="700">1. 合规调研样本平台</text>
    <text x="60" y="217" fill="#475569" font-size="12.5">对接见数（Credamo）、问卷星等正规平台，</text>
    <text x="60" y="235" fill="#475569" font-size="12.5">定向采买大湾区千份级青年脱敏一手样本</text>

    <rect x="46" y="258" width="276" height="72" rx="4" fill="#FFFFFF" stroke="#D5D9E3" stroke-width="1.2"/>
    <text x="60" y="280" fill="#1E293B" font-size="14" font-weight="700">2. 合规云与大模型/OCR 服务商</text>
    <text x="60" y="301" fill="#475569" font-size="12.5">采购国内头部合规云服务器、加密数据库</text>
    <text x="60" y="319" fill="#475569" font-size="12.5">及成熟商用大模型与账单/截屏 OCR 接口</text>

    <rect x="46" y="342" width="276" height="60" rx="4" fill="#FFFFFF" stroke="#D5D9E3" stroke-width="1.2"/>
    <text x="60" y="364" fill="#1E293B" font-size="14" font-weight="700">3. 公开统计与高校微观数据源</text>
    <text x="60" y="385" fill="#475569" font-size="12.2">统计局收支与时间公报、CHFS/CFPS 学术基线</text>

    <rect x="46" y="414" width="276" height="36" rx="4" fill="#E6EEF3"/>
    <text x="184" y="437" text-anchor="middle" fill="#2C5266" font-size="12.2" font-weight="700">阶段目标：上线App 1.0与首批付费试运营</text>

    <!-- Connector Stage 1 -> Stage 2 -->
    <line x1="338" y1="287" x2="378" y2="287" stroke="#4B798E" stroke-width="2.5" marker-end="url(#arr-teal)"/>

    <!-- ==================== STAGE 2 ==================== -->
    <rect x="382" y="110" width="308" height="354" rx="5" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="382" y="110" width="308" height="48" rx="5" fill="#4B798E"/>
    <rect x="382" y="146" width="308" height="12" fill="#4B798E"/>
    <text x="536" y="131" text-anchor="middle" fill="#FFFFFF" font-size="15.5" font-weight="700">阶段二 · 场景渠道与数据扩容</text>
    <text x="536" y="150" text-anchor="middle" fill="#E0EFF5" font-size="12">2028–2029 年（商业化增长 · 二期拓展）</text>

    <rect x="398" y="174" width="276" height="72" rx="4" fill="#FFFFFF" stroke="#D5D9E3" stroke-width="1.2"/>
    <text x="412" y="196" fill="#1E293B" font-size="14" font-weight="700">1. 高校与青年人才服务机构</text>
    <text x="412" y="217" fill="#475569" font-size="12.5">高校就业中心、大湾区青年人才驿站等，</text>
    <text x="412" y="235" fill="#475569" font-size="12.5">嵌入毕业季与入职前城市生活规划服务</text>

    <rect x="398" y="258" width="276" height="72" rx="4" fill="#FFFFFF" stroke="#D5D9E3" stroke-width="1.2"/>
    <text x="412" y="280" fill="#1E293B" font-size="14" font-weight="700">2. 青年长租公寓与企业校招方</text>
    <text x="412" y="301" fill="#475569" font-size="12.5">轻 B 端新员工福利团购（仅反馈匿名汇总</text>
    <text x="412" y="319" fill="#475569" font-size="12.5">指标，严格禁止访问任何个人收支明细）</text>

    <rect x="398" y="342" width="276" height="60" rx="4" fill="#FFFFFF" stroke="#D5D9E3" stroke-width="1.2"/>
    <text x="412" y="364" fill="#1E293B" font-size="14" font-weight="700">3. 场内合规数据交易机构</text>
    <text x="412" y="385" fill="#475569" font-size="12.5">拟经广州数据交易所等补充多城消费基线</text>

    <rect x="398" y="414" width="276" height="36" rx="4" fill="#E6EEF3"/>
    <text x="536" y="437" text-anchor="middle" fill="#2C5266" font-size="12.5" font-weight="700">阶段目标：跨城扩容与纯C端盈亏平衡</text>

    <!-- Connector Stage 2 -> Stage 3 -->
    <line x1="690" y1="287" x2="730" y2="287" stroke="#4B798E" stroke-width="2.5" marker-end="url(#arr-teal)"/>

    <!-- ==================== STAGE 3 ==================== -->
    <rect x="734" y="110" width="308" height="354" rx="5" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="734" y="110" width="308" height="48" rx="5" fill="#375A6B"/>
    <rect x="734" y="146" width="308" height="12" fill="#375A6B"/>
    <text x="888" y="131" text-anchor="middle" fill="#FFFFFF" font-size="15.5" font-weight="700">阶段三 · 持牌金融合规生态</text>
    <text x="888" y="150" text-anchor="middle" fill="#E0EFF5" font-size="12">2030 年起（远期规划 · 须独立合规论证）</text>

    <rect x="750" y="174" width="276" height="72" rx="4" fill="#FFFFFF" stroke="#D5D9E3" stroke-width="1.2"/>
    <text x="764" y="196" fill="#1E293B" font-size="14" font-weight="700">1. 持牌商业银行与支付机构</text>
    <text x="764" y="217" fill="#475569" font-size="12.5">探索用户授权下的账单自动同步与本人</text>
    <text x="764" y="235" fill="#475569" font-size="12.5">名下零钱专户/子账户按月自动分账划转</text>

    <rect x="750" y="258" width="276" height="72" rx="4" fill="#FFFFFF" stroke="#D5D9E3" stroke-width="1.2"/>
    <text x="764" y="280" fill="#1E293B" font-size="14" font-weight="700">2. 合规金融科普与稳健专区</text>
    <text x="764" y="301" fill="#475569" font-size="12.5">安全垫满额后，合规衔接持牌机构低门槛</text>
    <text x="764" y="319" fill="#475569" font-size="12.5">储蓄与现金管理科普服务（不荐个股代码）</text>

    <rect x="750" y="342" width="276" height="60" rx="4" fill="#FFF5F5" stroke="#E2B4B8" stroke-width="1.2"/>
    <text x="764" y="364" fill="#8B1E28" font-size="13.5" font-weight="700">严守金融牌照红线（绝不越界）</text>
    <text x="764" y="385" fill="#7F1D1D" font-size="12.2">不做放贷/助贷导流 · 不建资金池 · 不代客理财</text>

    <rect x="750" y="414" width="276" height="36" rx="4" fill="#E6EEF3"/>
    <text x="888" y="437" text-anchor="middle" fill="#2C5266" font-size="12.5" font-weight="700">阶段目标：规划—分账执行—复盘协同</text>
  </svg>
</div>
</body>
</html>
"""

def render(html: str, name: str, w: int, h: int, out_png: Path):
    html_file = SCRATCH / f"{name}.html"
    html_file.write_text(html, encoding="utf-8")
    cmd = [
        CHROME,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--hide-scrollbars",
        f"--user-data-dir=/tmp/chrome_org_{name}",
        "--force-device-scale-factor=3",
        f"--window-size={w},{h}",
        f"--screenshot={out_png}",
        html_file.as_uri(),
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    print(f"Rendered {out_png} ({out_png.stat().st_size:,} bytes)")

if __name__ == "__main__":
    render(ORG_HTML, "org_chart", 1120, 626, ASSETS / "02-org-and-governance.png")
    render(ECO_HTML, "eco_flow", 1120, 526, ASSETS / "03-partner-ecosystem.png")
