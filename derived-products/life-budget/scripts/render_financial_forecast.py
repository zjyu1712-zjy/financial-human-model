#!/usr/bin/env python3
"""Render high-DPI 5-year pure C-end financial forecast & NPV sensitivity chart for 本余."""
import struct
import subprocess
import zlib
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"
SCRATCH = Path("/tmp/benyu_render_tmp/fin_chart")
SCRATCH.mkdir(parents=True, exist_ok=True)
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

HTML = '<!doctype html><html><head><meta charset="utf-8"><style>\n* { box-sizing: border-box; margin: 0; padding: 0; }\nbody {\n  font-family: "PingFang SC", "Hiragino Sans GB", "STHeiti", "Helvetica Neue", Arial, sans-serif;\n  background: #FFFFFF;\n  color: #1A2433;\n  -webkit-font-smoothing: antialiased;\n  overflow: hidden;\n}\n.canvas {\n  width: 1040px;\n  height: 560px;\n  overflow: hidden;\n  padding: 16px 26px 12px 26px;\n  display: flex;\n  flex-direction: column;\n  justify-content: space-between;\n  background: #FFFFFF;\n}\n.header {\n  display: flex;\n  align-items: baseline;\n  justify-content: space-between;\n  gap: 10px;\n  border-bottom: 2px solid #2B5B84;\n  padding-bottom: 7px;\n  margin-bottom: 10px;\n}\n.title { font-size: 17px; font-weight: 700; color: #1B3B5C; letter-spacing: 0.2px; white-space: nowrap; }\n.sub { font-size: 11px; color: #5A6B7C; font-weight: 500; white-space: nowrap; }\n.footer-note {\n  margin-top: 8px;\n  font-size: 10.5px;\n  color: #6B7B8C;\n  display: flex;\n  justify-content: space-between;\n  border-top: 1px solid #E2EBF3;\n  padding-top: 6px;\n}\n\n.row { display: grid; grid-template-columns: 1.32fr 1fr; gap: 18px; flex: 1; }\n.panel {\n  border: 1.2px solid #D3E1EE; border-radius: 9px; padding: 12px 14px; background: #FAFDFE;\n  display: flex; flex-direction: column;\n}\n.p-title { font-size: 13.5px; font-weight: 700; color: #1B3B5C; margin-bottom: 6px; display: flex; justify-content: space-between; align-items: center; }\n.legend { display: flex; gap: 12px; font-size: 10.5px; color: #4A5C6E; }\n.dot { display: inline-block; width: 10px; height: 10px; border-radius: 2px; margin-right: 4px; vertical-align: middle; }\n.kpis {\n  display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; margin-top: 10px;\n}\n.kpi {\n  background: #F1F6FB; border-radius: 6px; padding: 7px 10px; text-align: center; border-top: 3px solid #2B5B84;\n}\n.kpi.g { border-top-color: #2E8B6E; background: #EFF9F5; }\n.kpi .kv { font-size: 15px; font-weight: 800; color: #1B3B5C; }\n.kpi.g .kv { color: #1E6E56; }\n.kpi .kl { font-size: 10px; color: #5A6B7C; margin-top: 2px; }\n</style></head><body><div class="canvas">\n  <div class="header">\n    <div class="title">《本余》2028–2032 五年纯 C 端经营预测与核心变量敏感性分析</div>\n    <div class="sub">2028–2032 纯 C 端独立模拟 · 初始资金 35 万元（金额单位：万元）</div>\n  </div>\n  <div class="row">\n    <div class="panel">\n      <div class="p-title">\n        <span>五年不含税营收、总成本费用与净利润趋势</span>\n        <div class="legend">\n          <span><i class="dot" style="background:#2B5B84"></i>不含税营收</span>\n          <span><i class="dot" style="background:#9BBAD8"></i>总成本费用</span>\n          <span><i class="dot" style="background:#2E8B6E"></i>净利润</span>\n        </div>\n      </div>\n      <svg viewBox="0 0 530 302" width="100%" height="265">\n        <line x1="52" y1="248.2" x2="515" y2="248.2" stroke="#94A7BA" stroke-width="1.4"/><text x="45" y="252.2" text-anchor="end" font-size="10.5" fill="#5A6B7C">0</text><line x1="52" y1="211.8" x2="515" y2="211.8" stroke="#E3ECF4" stroke-width="1"/><text x="45" y="215.8" text-anchor="end" font-size="10.5" fill="#5A6B7C">50</text><line x1="52" y1="175.5" x2="515" y2="175.5" stroke="#E3ECF4" stroke-width="1"/><text x="45" y="179.5" text-anchor="end" font-size="10.5" fill="#5A6B7C">100</text><line x1="52" y1="139.1" x2="515" y2="139.1" stroke="#E3ECF4" stroke-width="1"/><text x="45" y="143.1" text-anchor="end" font-size="10.5" fill="#5A6B7C">150</text><line x1="52" y1="102.7" x2="515" y2="102.7" stroke="#E3ECF4" stroke-width="1"/><text x="45" y="106.7" text-anchor="end" font-size="10.5" fill="#5A6B7C">200</text><line x1="52" y1="66.4" x2="515" y2="66.4" stroke="#E3ECF4" stroke-width="1"/><text x="45" y="70.4" text-anchor="end" font-size="10.5" fill="#5A6B7C">250</text><line x1="52" y1="30.0" x2="515" y2="30.0" stroke="#E3ECF4" stroke-width="1"/><text x="45" y="34.0" text-anchor="end" font-size="10.5" fill="#5A6B7C">300</text>\n        <rect x="74" y="247.0" width="22" height="1.2" rx="3" fill="#2B5B84"/><text x="85" y="242.0" text-anchor="middle" font-size="9.3" font-weight="700" fill="#1B3B5C">1.62</text><rect x="102" y="240.6" width="22" height="7.6" rx="3" fill="#9BBAD8"/><text x="113" y="235.6" text-anchor="middle" font-size="9.2" fill="#4C6782">10.47</text><text x="100" y="290" text-anchor="middle" font-size="11.5" font-weight="700" fill="#1A2433">2028年</text><rect x="166" y="237.6" width="22" height="10.6" rx="3" fill="#2B5B84"/><text x="177" y="232.6" text-anchor="middle" font-size="9.3" font-weight="700" fill="#1B3B5C">14.59</text><rect x="194" y="228.2" width="22" height="20.0" rx="3" fill="#9BBAD8"/><text x="205" y="223.2" text-anchor="middle" font-size="9.2" fill="#4C6782">27.54</text><text x="192" y="290" text-anchor="middle" font-size="11.5" font-weight="700" fill="#1A2433">2029年</text><rect x="258" y="207.8" width="22" height="40.4" rx="3" fill="#2B5B84"/><text x="269" y="202.8" text-anchor="middle" font-size="9.3" font-weight="700" fill="#1B3B5C">55.52</text><rect x="286" y="208.1" width="22" height="40.1" rx="3" fill="#9BBAD8"/><text x="297" y="203.1" text-anchor="middle" font-size="9.2" fill="#4C6782">55.18</text><text x="284" y="290" text-anchor="middle" font-size="11.5" font-weight="700" fill="#1A2433">2030年</text><rect x="350" y="146.8" width="22" height="101.4" rx="3" fill="#2B5B84"/><text x="361" y="141.8" text-anchor="middle" font-size="9.3" font-weight="700" fill="#1B3B5C">139.38</text><rect x="378" y="160.8" width="22" height="87.4" rx="3" fill="#9BBAD8"/><text x="389" y="155.8" text-anchor="middle" font-size="9.2" fill="#4C6782">120.16</text><text x="376" y="290" text-anchor="middle" font-size="11.5" font-weight="700" fill="#1A2433">2031年</text><rect x="442" y="49.3" width="22" height="198.9" rx="3" fill="#2B5B84"/><text x="453" y="44.3" text-anchor="middle" font-size="9.3" font-weight="700" fill="#1B3B5C">273.42</text><rect x="470" y="90.3" width="22" height="157.9" rx="3" fill="#9BBAD8"/><text x="481" y="85.3" text-anchor="middle" font-size="9.2" fill="#4C6782">217.08</text><text x="468" y="290" text-anchor="middle" font-size="11.5" font-weight="700" fill="#1A2433">2032年</text>\n        <polyline points="100.0,254.6 192.0,257.6 284.0,247.9 376.0,234.2 468.0,209.2" fill="none" stroke="#2E8B6E" stroke-width="2.8"/><circle cx="100.0" cy="254.6" r="4.5" fill="#FFFFFF" stroke="#D46A3E" stroke-width="2.5"/><text x="100.0" y="270.6" text-anchor="middle" font-size="9.6" font-weight="700" fill="#D46A3E" style="paint-order:stroke;stroke:#FFFFFF;stroke-width:3.5px;stroke-linejoin:round;">-8.85</text><circle cx="192.0" cy="257.6" r="4.5" fill="#FFFFFF" stroke="#D46A3E" stroke-width="2.5"/><text x="192.0" y="273.6" text-anchor="middle" font-size="9.6" font-weight="700" fill="#D46A3E" style="paint-order:stroke;stroke:#FFFFFF;stroke-width:3.5px;stroke-linejoin:round;">-12.95</text><circle cx="284.0" cy="247.9" r="4.5" fill="#FFFFFF" stroke="#1E6E56" stroke-width="2.5"/><text x="284.0" y="237.9" text-anchor="middle" font-size="9.6" font-weight="700" fill="#1E6E56" style="paint-order:stroke;stroke:#FFFFFF;stroke-width:3.5px;stroke-linejoin:round;">+0.35</text><circle cx="376.0" cy="234.2" r="4.5" fill="#FFFFFF" stroke="#1E6E56" stroke-width="2.5"/><text x="376.0" y="224.2" text-anchor="middle" font-size="9.6" font-weight="700" fill="#1E6E56" style="paint-order:stroke;stroke:#FFFFFF;stroke-width:3.5px;stroke-linejoin:round;">+19.22</text><circle cx="468.0" cy="209.2" r="4.5" fill="#FFFFFF" stroke="#1E6E56" stroke-width="2.5"/><text x="468.0" y="199.2" text-anchor="middle" font-size="9.6" font-weight="700" fill="#1E6E56" style="paint-order:stroke;stroke:#FFFFFF;stroke-width:3.5px;stroke-linejoin:round;">+53.63</text>\n      </svg>\n    </div>\n    <div class="panel">\n      <div class="p-title">\n        <span>±10% 核心变量对五年 NPV 敏感性龙卷风图</span>\n        <span style="font-size:10.5px;color:#5A6B7C;">贴现率 12%</span>\n      </div>\n      <svg viewBox="0 0 400 250" width="100%" height="218">\n        <line x1="125" y1="236" x2="385" y2="236" stroke="#C5D5E4" stroke-width="1"/>\n        <line x1="248.7" y1="34" x2="248.7" y2="232" stroke="#1B3B5C" stroke-width="1.6" stroke-dasharray="4,3"/><text x="248.7" y="25" text-anchor="middle" font-size="10" font-weight="700" fill="#1B3B5C">基准NPV: 28.44万</text><text x="108" y="70" text-anchor="end" font-size="11" font-weight="700" fill="#1B3B5C">订阅单价/ARPU</text><text x="108" y="86" text-anchor="end" font-size="9.5" fill="#5A6B7C">敏感系数 +10.19</text><rect x="166.9" y="56" width="81.8" height="14" rx="2" fill="#D4843E" opacity="0.88"/><text x="170.9" y="67" text-anchor="start" font-size="9.2" font-weight="700" fill="#FFFFFF">-10%: -1.1万</text><rect x="248.7" y="74" width="80.3" height="14" rx="2" fill="#2E8B6E" opacity="0.92"/><text x="325.1" y="85" text-anchor="end" font-size="9.2" font-weight="700" fill="#FFFFFF">+10%: 57.4万</text><text x="108" y="136" text-anchor="end" font-size="11" font-weight="700" fill="#1B3B5C">会员付费率/销量</text><text x="108" y="152" text-anchor="end" font-size="9.5" fill="#5A6B7C">敏感系数 +6.06</text><rect x="200.2" y="122" width="48.6" height="14" rx="2" fill="#D4843E" opacity="0.88"/><text x="196.2" y="133" text-anchor="end" font-size="9.2" font-weight="700" fill="#D4843E">-10%: 10.9万</text><rect x="248.7" y="140" width="47.8" height="14" rx="2" fill="#2E8B6E" opacity="0.92"/><text x="300.5" y="151" text-anchor="start" font-size="9.2" font-weight="700" fill="#2E8B6E">+10%: 45.7万</text><text x="108" y="202" text-anchor="end" font-size="11" font-weight="700" fill="#1B3B5C">单会员变动成本</text><text x="108" y="218" text-anchor="end" font-size="9.5" fill="#5A6B7C">敏感系数 -1.82</text><rect x="248.7" y="188" width="14.2" height="14" rx="2" fill="#2E8B6E" opacity="0.88"/><text x="266.9" y="199" text-anchor="start" font-size="9.2" font-weight="700" fill="#2E8B6E">-10%: 33.6万</text><rect x="234.4" y="206" width="14.3" height="14" rx="2" fill="#D4843E" opacity="0.92"/><text x="230.4" y="217" text-anchor="end" font-size="9.2" font-weight="700" fill="#D4843E">+10%: 23.3万</text>\n      </svg>\n      <div style="font-size:11px;color:#3E5060;line-height:1.5;background:#FFFFFF;border:1px solid #DCE7F2;border-radius:6px;padding:7px 9px;margin-top:4px;">\n        <strong>经营启示：</strong>订阅单价（敏感系数 10.19）与付费率（6.06）影响远高于单会员变动成本（-1.82），印证确定性规则引擎控 API 成本的轻资产高毛利优势。\n      </div>\n    </div>\n  </div>\n  <div class="kpis">\n    <div class="kpi"><div class="kv">2030 年（第 3 年）</div><div class="kl">纯 C 端实现扭亏为盈与正向经营现金流</div></div>\n    <div class="kpi g"><div class="kv">+28.44 万元 / 41.47%</div><div class="kl">纯 5 年保守 NPV（不含终值）与 IRR</div></div>\n    <div class="kpi"><div class="kv">4.02 年 / 4.19 年</div><div class="kl">静态回收期 / 动态回收期（@12%）</div></div>\n    <div class="kpi g"><div class="kv">7.07（含税） / 6.58</div><div class="kl">年度会员 LTV / CAC 单位经济健康度</div></div>\n  </div>\n  <div class="footer-note">\n    <span>注：全部数据由单一财务模型生成，三大报表严格配平；B 端二期展望未计入基准预测，仅作弹性增量</span>\n    <span>《本余》五年财务核心可视化</span>\n  </div>\n</div></body></html>'


def crop_png_top(png_path: Path, target_w: int, target_h: int):
    data = png_path.read_bytes()
    assert data[:8] == b"\x89PNG\r\n\x1a\n"
    pos = 8
    chunks = []
    idat = bytearray()
    ihdr = None
    while pos < len(data):
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        ctype = data[pos + 4:pos + 8]
        cdata = data[pos + 8:pos + 8 + length]
        pos += 12 + length
        if ctype == b"IHDR":
            ihdr = cdata
        elif ctype == b"IDAT":
            idat.extend(cdata)
        elif ctype == b"IEND":
            break
        else:
            chunks.append((ctype, cdata))
    w, h, bit_depth, color_type, comp, filt, interlace = struct.unpack(">IIBBBBB", ihdr)
    bpp = {2: 3, 6: 4}[color_type] * (bit_depth // 8)
    raw = zlib.decompress(bytes(idat))
    stride = 1 + w * bpp
    target_h = min(target_h, h)
    cropped_raw = raw[:target_h * stride]

    def mk(ct, cd):
        return struct.pack(">I", len(cd)) + ct + cd + struct.pack(">I", zlib.crc32(ct + cd) & 0xFFFFFFFF)

    new_ihdr = struct.pack(">IIBBBBB", w, target_h, bit_depth, color_type, comp, filt, interlace)
    out = bytearray(b"\x89PNG\r\n\x1a\n")
    out += mk(b"IHDR", new_ihdr)
    for ct, cd in chunks:
        out += mk(ct, cd)
    out += mk(b"IDAT", zlib.compress(cropped_raw, 6))
    out += mk(b"IEND", b"")
    png_path.write_bytes(bytes(out))


def main():
    ASSETS.mkdir(parents=True, exist_ok=True)
    html_file = SCRATCH / "financial_forecast.html"
    html_file.write_text(HTML, encoding="utf-8")
    out_png = ASSETS / "06-financial-forecast-chart.png"
    w, h = 1040, 560
    cmd = [
        CHROME,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--hide-scrollbars",
        "--user-data-dir=/tmp/chrome_benyu_fin_clean2",
        "--force-device-scale-factor=2",
        f"--window-size={w},{h + 140}",
        f"--screenshot={out_png}",
        html_file.as_uri(),
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    crop_png_top(out_png, w * 2, h * 2)
    print(f"Rendered {out_png} ({out_png.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
