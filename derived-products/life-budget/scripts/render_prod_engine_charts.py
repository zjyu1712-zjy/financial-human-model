#!/usr/bin/env python3
"""Render high-DPI publication-grade 图3 (产品模块与交互流程) & 图4 (四层混合决策引擎) for 本余.
Matches exact visual design system of 图1 & 图2 (#8B1E28 crimson, #4B798E/#375A6B slate-teal, PingFang SC, 3x DPI).
"""
import subprocess
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"
SCRATCH = Path("/tmp/benyu_render_tmp/prod_engine")
SCRATCH.mkdir(parents=True, exist_ok=True)
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

FIG3_HTML = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8" />
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  html, body {
    width: 1120px;
    height: 556px;
    background: #FFFFFF;
    font-family: "PingFang SC", "Hiragino Sans GB", "Heiti SC", "Microsoft YaHei", sans-serif;
    overflow: hidden;
  }
  .wrap {
    width: 1120px;
    height: 556px;
    padding: 16px 24px;
    display: flex;
    align-items: center;
    justify-content: center;
  }
  svg { width: 1072px; height: 524px; display: block; }
</style>
</head>
<body>
<div class="wrap">
  <svg viewBox="0 0 1072 524" xmlns="http://www.w3.org/2000/svg">
    <defs>
      <marker id="arr-red" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7.5" markerHeight="7.5" orient="auto">
        <path d="M 0 1 L 9 5 L 0 9 z" fill="#8B1E28"/>
      </marker>
      <marker id="arr-teal" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7.5" markerHeight="7.5" orient="auto">
        <path d="M 0 1 L 9 5 L 0 9 z" fill="#4B798E"/>
      </marker>
    </defs>

    <!-- Clean outer frame -->
    <rect x="2" y="2" width="1068" height="520" rx="6" fill="#FFFFFF" stroke="#E5E9F0" stroke-width="1"/>

    <!-- ==================== TIER 1: USER JOURNEY RIBBON ==================== -->
    <!-- Label pill on far left? No, cleaner: subtle section caption bar on top -->
    <rect x="26" y="18" width="1020" height="78" rx="5" fill="#FDF8F8" stroke="#E2B4B8" stroke-width="1.2"/>
    <rect x="26" y="18" width="124" height="78" rx="5" fill="#8B1E28"/>
    <rect x="138" y="18" width="12" height="78" fill="#8B1E28"/>
    <text x="88" y="52" text-anchor="middle" fill="#FFFFFF" font-size="15.5" font-weight="700" letter-spacing="1">用户交互</text>
    <text x="88" y="74" text-anchor="middle" fill="#FDE8EA" font-size="14" font-weight="600" letter-spacing="1">四步流程</text>

    <!-- Step 1: x=166, w=196 -->
    <rect x="166" y="30" width="196" height="54" rx="4" fill="#FFFFFF" stroke="#D5D9E3" stroke-width="1.2"/>
    <circle cx="188" cy="48" r="10.5" fill="#8B1E28"/>
    <text x="188" y="52.5" text-anchor="middle" fill="#FFFFFF" font-size="11.5" font-weight="700">1</text>
    <text x="206" y="52.5" fill="#1E293B" font-size="13.5" font-weight="700">同城开销参照</text>
    <text x="178" y="73" fill="#475569" font-size="11.8">选城市与薪资 · 看清同龄花费</text>

    <line x1="362" y1="57" x2="386" y2="57" stroke="#8B1E28" stroke-width="2" marker-end="url(#arr-red)"/>

    <!-- Step 2: x=390, w=196 -->
    <rect x="390" y="30" width="196" height="54" rx="4" fill="#FFFFFF" stroke="#D5D9E3" stroke-width="1.2"/>
    <circle cx="412" cy="48" r="10.5" fill="#8B1E28"/>
    <text x="412" y="52.5" text-anchor="middle" fill="#FFFFFF" font-size="11.5" font-weight="700">2</text>
    <text x="430" y="52.5" fill="#1E293B" font-size="13.5" font-weight="700">渐进建档识偏好</text>
    <text x="402" y="73" fill="#475569" font-size="11.8">按需填收支时间 · 勾出核心热爱</text>

    <line x1="586" y1="57" x2="610" y2="57" stroke="#8B1E28" stroke-width="2" marker-end="url(#arr-red)"/>

    <!-- Step 3: x=614, w=196 -->
    <rect x="614" y="30" width="196" height="54" rx="4" fill="#FFFFFF" stroke="#D5D9E3" stroke-width="1.2"/>
    <circle cx="636" cy="48" r="10.5" fill="#8B1E28"/>
    <text x="636" y="52.5" text-anchor="middle" fill="#FFFFFF" font-size="11.5" font-weight="700">3</text>
    <text x="654" y="52.5" fill="#1E293B" font-size="13.5" font-weight="700">消费前推演决策</text>
    <text x="626" y="73" fill="#475569" font-size="11.8">推演半年余额 · 对比多套方案</text>

    <line x1="810" y1="57" x2="834" y2="57" stroke="#8B1E28" stroke-width="2" marker-end="url(#arr-red)"/>

    <!-- Step 4: x=838, w=196 -->
    <rect x="838" y="30" width="196" height="54" rx="4" fill="#FFFFFF" stroke="#D5D9E3" stroke-width="1.2"/>
    <circle cx="860" cy="48" r="10.5" fill="#8B1E28"/>
    <text x="860" y="52.5" text-anchor="middle" fill="#FFFFFF" font-size="11.5" font-weight="700">4</text>
    <text x="878" y="52.5" fill="#1E293B" font-size="13.5" font-weight="700">周期复盘与重调</text>
    <text x="850" y="73" fill="#475569" font-size="11.8">周/月轻量复盘 · 动态调整计划</text>

    <!-- Downward arrows from Ribbon to 4 Modules (centers: 147, 407, 667, 927) -->
    <line x1="147" y1="96" x2="147" y2="128" stroke="#4B798E" stroke-width="2" marker-end="url(#arr-teal)"/>
    <line x1="407" y1="96" x2="407" y2="128" stroke="#4B798E" stroke-width="2" marker-end="url(#arr-teal)"/>
    <line x1="667" y1="96" x2="667" y2="128" stroke="#4B798E" stroke-width="2" marker-end="url(#arr-teal)"/>
    <line x1="927" y1="96" x2="927" y2="128" stroke="#4B798E" stroke-width="2" marker-end="url(#arr-teal)"/>

    <!-- ==================== TIER 2: 4 CORE MODULES ==================== -->
    <!-- Card width = 242, gap = 17.3 -> 26, 285, 544, 803 (right edge = 1045) -->
    <!-- Let's align exact centers:
         Card 1: x=26,  w=242, cx=147
         Card 2: x=286, w=242, cx=407
         Card 3: x=546, w=242, cx=667
         Card 4: x=806, w=240, cx=926 (or total 1020: 26..1046 -> w=243, gap=16 -> 26, 285, 544, 803 -> 1046!) -->

    <!-- Module 1: 成本参考 -->
    <rect x="26" y="132" width="242" height="252" rx="5" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.4"/>
    <rect x="26" y="132" width="242" height="44" rx="5" fill="#4B798E"/>
    <rect x="26" y="164" width="242" height="12" fill="#4B798E"/>
    <text x="147" y="159" text-anchor="middle" fill="#FFFFFF" font-size="15.5" font-weight="700">模块一 · 成本参考</text>

    <rect x="38" y="188" width="218" height="84" rx="4" fill="#FFFFFF" stroke="#D5D9E3" stroke-width="1.2"/>
    <text x="50" y="210" fill="#1E293B" font-size="13.5" font-weight="700">同城真实开销参照</text>
    <text x="50" y="232" fill="#475569" font-size="12.2">按城市与薪资档，展示同龄人</text>
    <text x="50" y="250" fill="#475569" font-size="12.2">房租、饮食、娱乐分位区间</text>

    <rect x="38" y="284" width="218" height="84" rx="4" fill="#FFFFFF" stroke="#D5D9E3" stroke-width="1.2"/>
    <text x="50" y="306" fill="#1E293B" font-size="13.5" font-weight="700">一键情景切换对比</text>
    <text x="50" y="328" fill="#475569" font-size="12.2">一键对比合租/独居与跨城 Offer</text>
    <text x="50" y="346" fill="#475569" font-size="12.2">扣税及房租后的真实月结余</text>

    <!-- Module 2: 智能预算 -->
    <rect x="286" y="132" width="242" height="252" rx="5" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.4"/>
    <rect x="286" y="132" width="242" height="44" rx="5" fill="#4B798E"/>
    <rect x="286" y="164" width="242" height="12" fill="#4B798E"/>
    <text x="407" y="159" text-anchor="middle" fill="#FFFFFF" font-size="15.5" font-weight="700">模块二 · 智能预算</text>

    <rect x="298" y="188" width="218" height="84" rx="4" fill="#FFFFFF" stroke="#D5D9E3" stroke-width="1.2"/>
    <text x="310" y="210" fill="#1E293B" font-size="13.5" font-weight="700">八项映射四心理账户</text>
    <text x="310" y="232" fill="#475569" font-size="12.2">生活保障、快乐生活、预防缓冲</text>
    <text x="310" y="250" fill="#475569" font-size="12.2">与成长投资，兼顾刚需与热爱</text>

    <rect x="298" y="284" width="218" height="84" rx="4" fill="#FFFFFF" stroke="#D5D9E3" stroke-width="1.2"/>
    <text x="310" y="306" fill="#1E293B" font-size="13.5" font-weight="700">底气天数与安全底线</text>
    <text x="310" y="328" fill="#475569" font-size="12.2">3 个月刚性开支折算“底气天数”</text>
    <text x="310" y="346" fill="#475569" font-size="12.2">并单设月内防见底安全底线</text>

    <!-- Module 3: 消费决策与目标 -->
    <rect x="546" y="132" width="242" height="252" rx="5" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.4"/>
    <rect x="546" y="132" width="242" height="44" rx="5" fill="#4B798E"/>
    <rect x="546" y="164" width="242" height="12" fill="#4B798E"/>
    <text x="667" y="159" text-anchor="middle" fill="#FFFFFF" font-size="15.5" font-weight="700">模块三 · 消费决策与目标</text>

    <rect x="558" y="188" width="218" height="84" rx="4" fill="#FFFFFF" stroke="#D5D9E3" stroke-width="1.2"/>
    <text x="570" y="210" fill="#1E293B" font-size="13.5" font-weight="700">未来 6 个月余额推演</text>
    <text x="570" y="232" fill="#475569" font-size="12.2">大额消费前自动推演逐月余额，</text>
    <text x="570" y="250" fill="#475569" font-size="12.2">提前预警季付房租等撞期缺口</text>

    <rect x="558" y="284" width="218" height="84" rx="4" fill="#FFFFFF" stroke="#D5D9E3" stroke-width="1.2"/>
    <text x="570" y="306" fill="#1E293B" font-size="13.5" font-weight="700">多目标进度联动</text>
    <text x="570" y="328" fill="#475569" font-size="12.2">量化展示提前实现一项心愿会</text>
    <text x="570" y="346" fill="#475569" font-size="12.2">让其他储蓄目标推迟多久</text>

    <!-- Module 4: 并行时间配置 -->
    <rect x="806" y="132" width="240" height="252" rx="5" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.4"/>
    <rect x="806" y="132" width="240" height="44" rx="5" fill="#375A6B"/>
    <rect x="806" y="164" width="240" height="12" fill="#375A6B"/>
    <text x="926" y="159" text-anchor="middle" fill="#FFFFFF" font-size="15.5" font-weight="700">模块四 · 并行时间配置</text>

    <rect x="818" y="188" width="216" height="84" rx="4" fill="#FFFFFF" stroke="#D5D9E3" stroke-width="1.2"/>
    <text x="830" y="210" fill="#1E293B" font-size="13.5" font-weight="700">周内四项规划与留白</text>
    <text x="830" y="232" fill="#475569" font-size="12.2">精简填报周计划并保留留白，</text>
    <text x="830" y="250" fill="#475569" font-size="12.2">授权后可结合屏幕时间轻复盘</text>

    <rect x="818" y="284" width="216" height="84" rx="4" fill="#FFFFFF" stroke="#D5D9E3" stroke-width="1.2"/>
    <text x="830" y="306" fill="#1E293B" font-size="13.5" font-weight="700">钱—时双向冲突预警</text>
    <text x="830" y="328" fill="#475569" font-size="12.2">识别易吃灰付费学习与高耗神</text>
    <text x="830" y="346" fill="#475569" font-size="12.2">省钱方案，减少时间与金钱浪费</text>

    <!-- Shared bus connecting all 4 modules to BOTH bottom foundation bars -->
    <line x1="147" y1="384" x2="147" y2="400" stroke="#64748B" stroke-width="1.8"/>
    <line x1="407" y1="384" x2="407" y2="400" stroke="#64748B" stroke-width="1.8"/>
    <line x1="667" y1="384" x2="667" y2="400" stroke="#64748B" stroke-width="1.8"/>
    <line x1="926" y1="384" x2="926" y2="400" stroke="#64748B" stroke-width="1.8"/>
    <line x1="147" y1="400" x2="926" y2="400" stroke="#64748B" stroke-width="1.8"/>
    <line x1="277" y1="400" x2="277" y2="416" stroke="#4B798E" stroke-width="2"/>
    <line x1="796" y1="400" x2="796" y2="416" stroke="#8B1E28" stroke-width="2"/>

    <!-- ==================== TIER 3: SHARED FOUNDATION ==================== -->
    <!-- Left Foundation: Unified Archive & Membership -->
    <rect x="26" y="416" width="502" height="84" rx="5" fill="#E6EEF3" stroke="#9BB6C5" stroke-width="1.3"/>
    <rect x="26" y="416" width="8" height="84" rx="3" fill="#4B798E"/>
    <text x="50" y="446" fill="#1E3A4C" font-size="15" font-weight="700">底层数据与权益共用：统一个人资源档案 + 会员体系</text>
    <text x="50" y="470" fill="#334E5E" font-size="12.6">一次渐进建档，四大模块共享复用，避免重复填报；</text>
    <text x="50" y="489" fill="#334E5E" font-size="12.6">预算决策与周时间管理共用同一会员体系，借周频使用沉淀长期留存。</text>

    <!-- Right Foundation: Custom Cat Companion Layer -->
    <rect x="546" y="416" width="500" height="84" rx="5" fill="#FFF5F5" stroke="#E2B4B8" stroke-width="1.3"/>
    <rect x="546" y="416" width="8" height="84" rx="3" fill="#8B1E28"/>
    <text x="570" y="446" fill="#8B1E28" font-size="15" font-weight="700">情绪交互与留存中枢：定制陪伴猫咪</text>
    <text x="570" y="470" fill="#6B212A" font-size="12.6">承担正向庆祝、焦虑安抚、临近破线提醒与加班关怀；</text>
    <text x="570" y="489" fill="#6B212A" font-size="12.6">经用户授权记忆消费偏好与压力周期，陪用户温和重调可执行方案。</text>
  </svg>
</div>
</body>
</html>
"""

FIG4_HTML = """<!DOCTYPE html>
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
    padding: 16px 24px;
    display: flex;
    align-items: center;
    justify-content: center;
  }
  svg { width: 1072px; height: 594px; display: block; }
</style>
</head>
<body>
<div class="wrap">
  <svg viewBox="0 0 1072 594" xmlns="http://www.w3.org/2000/svg">
    <defs>
      <marker id="arr-teal" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7.5" markerHeight="7.5" orient="auto">
        <path d="M 0 1 L 9 5 L 0 9 z" fill="#4B798E"/>
      </marker>
      <marker id="arr-red" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7.5" markerHeight="7.5" orient="auto">
        <path d="M 0 1 L 9 5 L 0 9 z" fill="#8B1E28"/>
      </marker>
      <marker id="arr-up" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7.5" markerHeight="7.5" orient="auto">
        <path d="M 0 1 L 9 5 L 0 9 z" fill="#375A6B"/>
      </marker>
    </defs>

    <!-- Outer clean frame -->
    <rect x="2" y="2" width="1068" height="590" rx="6" fill="#FFFFFF" stroke="#E5E9F0" stroke-width="1"/>

    <!-- Top Core Principle Header -->
    <rect x="26" y="18" width="1020" height="46" rx="4" fill="#8B1E28"/>
    <text x="536" y="47" text-anchor="middle" fill="#FFFFFF" font-size="17.5" font-weight="700" letter-spacing="1.2">《本余》四层解耦混合决策引擎（核心原则：独立程序算账 · 大模型仅作约束解读）</text>

    <!-- Column headers above the 4 stacked layers -->
    <text x="114" y="84" text-anchor="middle" fill="#64748B" font-size="12" font-weight="700">引擎层级（解耦可替换）</text>
    <text x="334" y="84" text-anchor="middle" fill="#64748B" font-size="12" font-weight="700">输入 → 输出</text>
    <text x="652" y="84" text-anchor="middle" fill="#64748B" font-size="12" font-weight="700">核心运行机制</text>
    <text x="952" y="84" text-anchor="middle" fill="#64748B" font-size="12" font-weight="700">可验证硬指标</text>

    <!-- ==================== LAYER 1 ==================== -->
    <rect x="26" y="92" width="1020" height="72" rx="5" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.3"/>
    <rect x="26" y="92" width="174" height="72" rx="5" fill="#4B798E"/>
    <rect x="188" y="92" width="12" height="72" fill="#4B798E"/>
    <text x="113" y="124" text-anchor="middle" fill="#FFFFFF" font-size="15.5" font-weight="700">① 输入解析层</text>
    <text x="113" y="146" text-anchor="middle" fill="#DCEEF5" font-size="11.8">数据采集与结构化</text>

    <text x="216" y="122" fill="#1E293B" font-size="12.8" font-weight="600">账单截图、收支与周时间</text>
    <text x="216" y="145" fill="#4B798E" font-size="12.8" font-weight="700">→ 标准化个人资源档案</text>
    <line x1="454" y1="104" x2="454" y2="152" stroke="#E2E8F0" stroke-width="1.2"/>

    <text x="472" y="122" fill="#334155" font-size="12.8">调用 OCR 与语义接口辅助识别，须经用户一键核对确认；</text>
    <text x="472" y="145" fill="#334155" font-size="12.8">缺失项显式标记“待补充”，绝不擅自猜测补全数字。</text>

    <rect x="866" y="106" width="166" height="44" rx="4" fill="#E6EEF3"/>
    <text x="949" y="125" text-anchor="middle" fill="#1E3A4C" font-size="12.5" font-weight="700">入模数据 100%</text>
    <text x="949" y="142" text-anchor="middle" fill="#2C5266" font-size="11.8">经用户本人确认</text>

    <!-- Down Arrow 1 -> 2 -->
    <line x1="113" y1="164" x2="113" y2="184" stroke="#4B798E" stroke-width="2" marker-end="url(#arr-teal)"/>

    <!-- ==================== LAYER 2 (HIGHLIGHTED CORE MATH) ==================== -->
    <rect x="26" y="188" width="1020" height="78" rx="5" fill="#FFFDFD" stroke="#D89CA2" stroke-width="1.6"/>
    <rect x="26" y="188" width="174" height="78" rx="5" fill="#8B1E28"/>
    <rect x="188" y="188" width="12" height="78" fill="#8B1E28"/>
    <text x="113" y="222" text-anchor="middle" fill="#FFFFFF" font-size="15.5" font-weight="700">② 确定性计算层</text>
    <text x="113" y="245" text-anchor="middle" fill="#FDE2E4" font-size="11.8">纯规则程序 · 零幻觉</text>

    <text x="216" y="220" fill="#1E293B" font-size="12.8" font-weight="600">标准化个人资源档案</text>
    <text x="216" y="244" fill="#8B1E28" font-size="12.8" font-weight="700">→ 逐日余额、谷底与半年缺口</text>
    <line x1="454" y1="200" x2="454" y2="254" stroke="#F1D4D7" stroke-width="1.2"/>

    <text x="472" y="220" fill="#334155" font-size="12.8">独立程序严格核算预算与现金流（F+C+P+S ≤ Y；B(t) ≥ Bmin），</text>
    <text x="472" y="244" fill="#334155" font-size="12.8">同输入必得同输出，全程可逐笔复核；大模型严禁参与算账。</text>

    <rect x="866" y="203" width="166" height="48" rx="4" fill="#FFF5F5" stroke="#E2B4B8" stroke-width="1"/>
    <text x="949" y="224" text-anchor="middle" fill="#8B1E28" font-size="12.5" font-weight="700">算术误差 = 0</text>
    <text x="949" y="242" text-anchor="middle" fill="#7F1D1D" font-size="11.5">已通过 216 项边界测试</text>

    <!-- Down Arrow 2 -> 3 -->
    <line x1="113" y1="266" x2="113" y2="286" stroke="#8B1E28" stroke-width="2" marker-end="url(#arr-red)"/>

    <!-- ==================== LAYER 3 ==================== -->
    <rect x="26" y="290" width="1020" height="72" rx="5" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.3"/>
    <rect x="26" y="290" width="174" height="72" rx="5" fill="#4B798E"/>
    <rect x="188" y="290" width="12" height="72" fill="#4B798E"/>
    <text x="113" y="322" text-anchor="middle" fill="#FFFFFF" font-size="15.5" font-weight="700">③ 方案排序层</text>
    <text x="113" y="344" text-anchor="middle" fill="#DCEEF5" font-size="11.8">约束过滤与多维权衡</text>

    <text x="216" y="320" fill="#1E293B" font-size="12.8" font-weight="600">多套候选收支与目标方案</text>
    <text x="216" y="343" fill="#4B798E" font-size="12.8" font-weight="700">→ 3—5 套最优方案及依据</text>
    <line x1="454" y1="302" x2="454" y2="350" stroke="#E2E8F0" stroke-width="1.2"/>

    <text x="472" y="320" fill="#334155" font-size="12.8">按偏好保留、资金安全、目标进度、时间可行四维加权排序；</text>
    <text x="472" y="343" fill="#334155" font-size="12.8">触碰安全底线直接淘汰，全部无解时明示缺口与可调条件。</text>

    <rect x="866" y="304" width="166" height="44" rx="4" fill="#E6EEF3"/>
    <text x="949" y="323" text-anchor="middle" fill="#1E3A4C" font-size="12.5" font-weight="700">无解情景 100%</text>
    <text x="949" y="340" text-anchor="middle" fill="#2C5266" font-size="11.8">给出缺口与松绑条件</text>

    <!-- Down Arrow 3 -> 4 -->
    <line x1="113" y1="362" x2="113" y2="382" stroke="#4B798E" stroke-width="2" marker-end="url(#arr-teal)"/>

    <!-- ==================== LAYER 4 ==================== -->
    <rect x="26" y="386" width="1020" height="72" rx="5" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.3"/>
    <rect x="26" y="386" width="174" height="72" rx="5" fill="#375A6B"/>
    <rect x="188" y="386" width="12" height="72" fill="#375A6B"/>
    <text x="113" y="418" text-anchor="middle" fill="#FFFFFF" font-size="15.5" font-weight="700">④ AI 约束解释层</text>
    <text x="113" y="440" text-anchor="middle" fill="#DCEEF5" font-size="11.8">个性化表达与核验兜底</text>

    <text x="216" y="416" fill="#1E293B" font-size="12.8" font-weight="600">结构化测算结果与排序</text>
    <text x="216" y="439" fill="#375A6B" font-size="12.8" font-weight="700">→ 清晰易懂的个性化解读</text>
    <line x1="454" y1="398" x2="454" y2="446" stroke="#E2E8F0" stroke-width="1.2"/>

    <text x="472" y="416" fill="#334155" font-size="12.8">大模型结合用户偏好与猫咪语气解释不同方案的利弊取舍；</text>
    <text x="472" y="439" fill="#334155" font-size="12.8">输出自动与底层数字比对，一旦检出偏差立即退回标准模板。</text>

    <rect x="866" y="400" width="166" height="44" rx="4" fill="#FFF5F5" stroke="#E2B4B8" stroke-width="1"/>
    <text x="949" y="419" text-anchor="middle" fill="#8B1E28" font-size="12.5" font-weight="700">文数一致率 100%</text>
    <text x="949" y="436" text-anchor="middle" fill="#7F1D1D" font-size="11.5">偏差自动退回标准模板</text>

    <!-- Upward arrows from 3 isolated DBs to Engine -->
    <line x1="188" y1="490" x2="188" y2="462" stroke="#375A6B" stroke-width="2" marker-end="url(#arr-up)"/>
    <line x1="536" y1="490" x2="536" y2="462" stroke="#375A6B" stroke-width="2" marker-end="url(#arr-up)"/>
    <line x1="884" y1="490" x2="884" y2="462" stroke="#375A6B" stroke-width="2" marker-end="url(#arr-up)"/>

    <!-- ==================== TIER 3: 3 ISOLATED DATABASES ==================== -->
    <!-- DB 1: x=26, w=324, cx=188 -->
    <rect x="26" y="492" width="324" height="82" rx="5" fill="#E6EEF3" stroke="#9BB6C5" stroke-width="1.3"/>
    <rect x="26" y="492" width="324" height="28" rx="5" fill="#375A6B"/>
    <rect x="26" y="512" width="324" height="8" fill="#375A6B"/>
    <text x="188" y="511" text-anchor="middle" fill="#FFFFFF" font-size="13.5" font-weight="700">数据库 1 · 城市生活成本库</text>
    <text x="42" y="542" fill="#1E3A4C" font-size="12.2">官方统计与合规授权口径，覆盖分城分薪</text>
    <text x="42" y="561" fill="#334E5E" font-size="12.2">房租、饮食、通勤与基础消费参考区间</text>

    <!-- DB 2: x=374, w=324, cx=536 -->
    <rect x="374" y="492" width="324" height="82" rx="5" fill="#E6EEF3" stroke="#9BB6C5" stroke-width="1.3"/>
    <rect x="374" y="492" width="324" height="28" rx="5" fill="#375A6B"/>
    <rect x="374" y="512" width="324" height="8" fill="#375A6B"/>
    <text x="536" y="511" text-anchor="middle" fill="#FFFFFF" font-size="13.5" font-weight="700">数据库 2 · 青年行为参考库</text>
    <text x="390" y="542" fill="#1E3A4C" font-size="12.2">大湾区千份级分层调研与授权匿名汇总，</text>
    <text x="390" y="561" fill="#334E5E" font-size="12.2">细分样本 n ≥ 30 起步披露中位数与分位</text>

    <!-- DB 3: x=722, w=324, cx=884 -->
    <rect x="722" y="492" width="324" height="82" rx="5" fill="#FFF5F5" stroke="#E2B4B8" stroke-width="1.3"/>
    <rect x="722" y="492" width="324" height="28" rx="5" fill="#8B1E28"/>
    <rect x="722" y="512" width="324" height="8" fill="#8B1E28"/>
    <text x="884" y="511" text-anchor="middle" fill="#FFFFFF" font-size="13.5" font-weight="700">数据库 3 · 个人资源规划库（物理隔离）</text>
    <text x="738" y="542" fill="#6B212A" font-size="12.2">独立加密存储与权限隔离，绝不触碰</text>
    <text x="738" y="561" fill="#6B212A" font-size="12.2">银行卡密码；支持随时免费导出删除</text>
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
        f"--user-data-dir=/tmp/chrome_pe_{name}",
        "--force-device-scale-factor=3",
        f"--window-size={w},{h}",
        f"--screenshot={out_png}",
        html_file.as_uri(),
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    print(f"Rendered {out_png} ({out_png.stat().st_size:,} bytes)")

if __name__ == "__main__":
    render(FIG3_HTML, "fig3_product_flow", 1120, 556, ASSETS / "04-product-modules-flow.png")
    render(FIG4_HTML, "fig4_decision_engine", 1120, 626, ASSETS / "05-hybrid-decision-engine.png")
