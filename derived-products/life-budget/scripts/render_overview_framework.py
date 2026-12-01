#!/usr/bin/env python3
"""Render v6 overview framework diagram for 本余:
Flips Tier 01 (为什么干) to lead with concrete visceral pain consequences ("so what?")
as the big bold red headline, paired with a crisp 2-line cause underneath,
while preserving v5's spotless 3-line concrete App business cards and large print-ready typography.
"""
import subprocess
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"
SCRATCH = Path("/tmp/benyu_render_tmp/overview")
SCRATCH.mkdir(parents=True, exist_ok=True)
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

HTML = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8" />
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  html, body {
    width: 980px;
    height: 786px;
    background: #FFFFFF;
    font-family: "PingFang SC", "Hiragino Sans GB", "Heiti SC", "Microsoft YaHei", sans-serif;
    -webkit-font-smoothing: antialiased;
    color: #0F172A;
    overflow: hidden;
  }

  .canvas {
    width: 980px;
    height: 786px;
    padding: 22px 26px 32px;
    background: #FFFFFF;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }

  /* ===== HEADER ===== */
  .header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding-bottom: 12px;
    border-bottom: 2.5px solid #E2E8F0;
  }
  .h-left {
    display: flex;
    align-items: center;
    gap: 12px;
  }
  .brand {
    background: #961F2D;
    color: #FFFFFF;
    font-size: 18px;
    font-weight: 800;
    padding: 5px 14px;
    border-radius: 8px;
    letter-spacing: 1px;
  }
  .h-title {
    font-size: 26px;
    font-weight: 800;
    color: #0F172A;
    letter-spacing: 0.5px;
  }
  .h-right {
    text-align: right;
    display: flex;
    flex-direction: column;
    gap: 2px;
  }
  .h-target {
    font-size: 15px;
    font-weight: 700;
    color: #475569;
  }
  .h-slogan {
    font-size: 16.5px;
    font-weight: 800;
    color: #961F2D;
    letter-spacing: 0.3px;
  }

  /* ===== TIER LAYOUT ===== */
  .tier {
    display: grid;
    grid-template-columns: 112px 1fr;
    gap: 14px;
    align-items: stretch;
  }

  .rail {
    border-radius: 12px;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    gap: 3px;
    color: #FFFFFF;
    text-align: center;
    padding: 10px 6px;
  }
  .r-why  { background: linear-gradient(160deg, #A82434 0%, #831926 100%); }
  .r-what { background: linear-gradient(160deg, #356882 0%, #244C61 100%); }
  .r-how  { background: linear-gradient(160deg, #253E52 0%, #172A3A 100%); }
  .r-num {
    font-size: 13px;
    font-weight: 800;
    opacity: 0.85;
    letter-spacing: 1px;
  }
  .r-main {
    font-size: 22px;
    font-weight: 800;
    letter-spacing: 1px;
  }

  /* ===== 4-COL CARDS ===== */
  .grid-4 {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 12px;
  }

  .pain-card {
    background: #FFF7F8;
    border: 2px solid #EBC2C8;
    border-radius: 12px;
    padding: 14px 10px;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    gap: 8px;
  }
  .pain-kw {
    width: 100%;
    font-size: 16.8px;
    font-weight: 800;
    color: #8E1B29;
    padding-bottom: 6px;
    border-bottom: 1.5px dashed #ECC5CC;
    white-space: nowrap;
  }
  .pain-sub {
    font-size: 14px;
    font-weight: 600;
    color: #475569;
    line-height: 1.5;
  }

  .what-stack {
    display: flex;
    flex-direction: column;
    gap: 11px;
  }
  .sol-card {
    background: #F3F8FC;
    border: 2px solid #BCD5E3;
    border-radius: 12px;
    padding: 15px 13px 14px;
    display: flex;
    flex-direction: column;
    align-items: flex-start;
    justify-content: flex-start;
    gap: 9px;
  }
  .sol-kw {
    width: 100%;
    text-align: center;
    font-size: 19px;
    font-weight: 800;
    color: #1B4961;
    padding-bottom: 7px;
    border-bottom: 1.5px dashed #C7DCE8;
  }
  .sol-plain {
    font-size: 14.5px;
    font-weight: 600;
    color: #1E293B;
    line-height: 1.55;
    text-align: left;
  }
  .sol-plain b {
    color: #1B4961;
    font-weight: 800;
  }

  /* CAT BAR */
  .cat-bar {
    background: #FFFFFF;
    border: 2px solid #E4B7BF;
    border-radius: 10px;
    padding: 11px 16px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
  }
  .cat-left {
    display: flex;
    align-items: center;
    gap: 7px;
    font-size: 17.5px;
    font-weight: 800;
    color: #8E1B29;
    white-space: nowrap;
  }
  .cat-right {
    font-size: 14.8px;
    font-weight: 600;
    color: #334155;
  }

  /* ARROWS */
  .arrow-row {
    display: grid;
    grid-template-columns: 112px 1fr;
    gap: 14px;
    height: 24px;
  }
  .arr-4 { display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; }
  .arr-3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 14px; }
  .arr-c { display: flex; align-items: center; justify-content: center; }

  /* 3-COL HOW CARDS */
  .grid-3 {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 14px;
  }
  .how-card {
    background: #F8FAFC;
    border: 2px solid #CBD5E1;
    border-radius: 12px;
    padding: 15px 14px;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    gap: 8px;
  }
  .how-kw {
    font-size: 19px;
    font-weight: 800;
    color: #0F172A;
  }
  .how-sub {
    font-size: 15px;
    font-weight: 700;
    color: #334155;
    line-height: 1.45;
  }
  .how-sub b {
    color: #8E1B29;
    font-weight: 800;
  }

  /* FOOTER */
  .footer {
    background: linear-gradient(90deg, #1B364D 0%, #2D5A73 55%, #861B27 100%);
    border-radius: 10px;
    padding: 12px 20px;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 22px;
    color: #FFFFFF;
    font-size: 19px;
    font-weight: 800;
    letter-spacing: 0.6px;
  }
  .f-plus { opacity: 0.55; font-weight: 500; }
</style>
</head>
<body>
<div class="canvas">

  <!-- HEADER -->
  <div class="header">
    <div class="h-left">
      <span class="brand">本余 App</span>
      <div class="h-title">项目总览框架</div>
    </div>
    <div class="h-right">
      <div class="h-target">大湾区 22—28 岁独立租房青年</div>
      <div class="h-slogan">花钱不手抖 · 月底不心慌 · 下班有生活</div>
    </div>
  </div>

  <!-- 01 WHY -->
  <div class="tier">
    <div class="rail r-why">
      <span class="r-num">01</span>
      <span class="r-main">为什么干</span>
    </div>
    <div class="grid-4">
      <div class="pain-card">
        <div class="pain-kw">花超月光 · 透支消费</div>
        <div class="pain-sub">刚独立缺乏同城开销<br>与应留存款参照</div>
      </div>
      <div class="pain-card">
        <div class="pain-kw">花钱愧疚 · 理财焦虑</div>
        <div class="pain-sub">分不清保底与可支配钱<br>怕花错又怕理财踩坑</div>
      </div>
      <div class="pain-card">
        <div class="pain-kw">大额撞房租 · 资金吃紧</div>
        <div class="pain-sub">买大件前看不清半年<br>余额，心愿间难取舍</div>
      </div>
      <div class="pain-card">
        <div class="pain-kw">报复熬夜 · 买课吃灰</div>
        <div class="pain-sub">加班精力耗尽，花钱<br>自我提升却无暇坚持</div>
      </div>
    </div>
  </div>

  <!-- DOWN ARROWS -->
  <div class="arrow-row">
    <div></div>
    <div class="arr-4">
      <div class="arr-c"><svg width="26" height="24" viewBox="0 0 26 24"><path d="M13 2v16m0 0l-7-7m7 7l7-7" fill="none" stroke="#961F2D" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
      <div class="arr-c"><svg width="26" height="24" viewBox="0 0 26 24"><path d="M13 2v16m0 0l-7-7m7 7l7-7" fill="none" stroke="#961F2D" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
      <div class="arr-c"><svg width="26" height="24" viewBox="0 0 26 24"><path d="M13 2v16m0 0l-7-7m7 7l7-7" fill="none" stroke="#961F2D" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
      <div class="arr-c"><svg width="26" height="24" viewBox="0 0 26 24"><path d="M13 2v16m0 0l-7-7m7 7l7-7" fill="none" stroke="#961F2D" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
    </div>
  </div>

  <!-- 02 WHAT -->
  <div class="tier">
    <div class="rail r-what">
      <span class="r-num">02</span>
      <span class="r-main">要干什么</span>
    </div>
    <div class="what-stack">
      <div class="grid-4">
        <div class="sol-card">
          <div class="sol-kw">① 成本参考</div>
          <div class="sol-plain">选城市薪资看同龄开销，<br>一键对比<b>合租独居</b>与<br><b>跨城 Offer</b> 真实结余。</div>
        </div>
        <div class="sol-card">
          <div class="sol-kw">② 智能预算</div>
          <div class="sol-plain">保障·快乐·缓冲·成长<br>四账户，算出<b>娱乐上限</b><br>与<b>断薪可撑天数</b>。</div>
        </div>
        <div class="sol-card">
          <div class="sol-kw">③ 消费决策</div>
          <div class="sol-plain">买大件前推演<b>半年余额</b>，<br>提前预警<b>季付房租撞期</b><br>与心愿推迟月数。</div>
        </div>
        <div class="sol-card">
          <div class="sol-kw">④ 时间配置</div>
          <div class="sol-plain">每周 5 秒填作息加班，<br>拦住<b>没空做的付费课</b>，<br>疲惫避开耗神省钱。</div>
        </div>
      </div>

      <div class="cat-bar">
        <div class="cat-left">
          <svg width="21" height="21" viewBox="0 0 24 24" fill="none" stroke="#8E1B29" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><path d="M12 5c.67 0 1.35.09 2 .26 1.78-2 5.03-2.84 6.42-2.26 1.4.58-.42 7-.42 7 .57 1.07 1 2.24 1 3.44C21 17.9 16.97 21 12 21s-9-3-9-7.56c0-1.25.5-2.4 1-3.44 0 0-1.89-6.42-.5-7 1.39-.58 4.72.23 6.5 2.23A9.04 9.04 0 0 1 12 5Z"/><path d="M8 14v.5"/><path d="M16 14v.5"/><path d="M11.25 16.25h1.5L12 17l-.75-.75Z"/></svg>
          <span>定制陪伴猫咪</span>
        </div>
        <div class="cat-right">记住你的爱好与加班周期，温和鼓励复盘；计划被打乱时陪你重新调出能坚持的方案</div>
      </div>
    </div>
  </div>

  <!-- UP ARROWS -->
  <div class="arrow-row">
    <div></div>
    <div class="arr-3">
      <div class="arr-c"><svg width="26" height="24" viewBox="0 0 26 24"><path d="M13 22V6m0 0l-7 7m7-7l7 7" fill="none" stroke="#2D5A73" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
      <div class="arr-c"><svg width="26" height="24" viewBox="0 0 26 24"><path d="M13 22V6m0 0l-7 7m7-7l7 7" fill="none" stroke="#2D5A73" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
      <div class="arr-c"><svg width="26" height="24" viewBox="0 0 26 24"><path d="M13 22V6m0 0l-7 7m7-7l7 7" fill="none" stroke="#2D5A73" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
    </div>
  </div>

  <!-- 03 HOW -->
  <div class="tier">
    <div class="rail r-how">
      <span class="r-num">03</span>
      <span class="r-main">怎么干成</span>
    </div>
    <div class="grid-3">
      <div class="how-card">
        <div class="how-kw">技术 · 算账与解读分离</div>
        <div class="how-sub">独立程序<b>0误差</b>算账 · AI只做解读</div>
      </div>
      <div class="how-card">
        <div class="how-kw">商业 · 纯C端订阅</div>
        <div class="how-sub">9.9抵扣 · 128年卡 · <b>绝不借贷</b></div>
      </div>
      <div class="how-card">
        <div class="how-kw">落地 · 2027实证交付</div>
        <div class="how-sub">千份大湾区调研 · <b>Q4上线App 1.0</b></div>
      </div>
    </div>
  </div>

  <!-- FOOTER -->
  <div class="footer">
    <span>稳定感（经济安全）</span>
    <span class="f-plus">＋</span>
    <span>快乐感（当下热爱）</span>
    <span class="f-plus">＋</span>
    <span>幸福感（长期成长）</span>
  </div>

</div>
</body>
</html>
"""

def main():
    html_file = SCRATCH / "overview_framework_v6.html"
    html_file.write_text(HTML, encoding="utf-8")
    out_png = ASSETS / "01-project-overview-framework.png"
    cmd = [
        CHROME,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--hide-scrollbars",
        "--user-data-dir=/tmp/chrome_overview_fw_v6",
        "--force-device-scale-factor=3",
        "--window-size=980,786",
        f"--screenshot={out_png}",
        html_file.as_uri(),
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    print(f"Rendered {out_png} ({out_png.stat().st_size:,} bytes)")

if __name__ == "__main__":
    main()
