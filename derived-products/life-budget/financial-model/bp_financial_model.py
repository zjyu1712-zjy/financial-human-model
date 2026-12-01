#!/usr/bin/env python3
"""Single-source-of-truth 5-Year Commercialization Financial Model (2028-2032)
for 《本余——基于AI与行为经济学的青年生活资源智能规划平台》.

Pure C-End Commercialization Simulation (initial capital 350,000 RMB:
100,000 RMB founder equity + 250,000 RMB policy/grant/seed financing,
incl. 10% = 35,000 RMB emergency contingency reserve).
All three statements (Income Statement, Balance Sheet, Cash Flow Statement) balance to 0.00 RMB.
"""

import json
import math
from pathlib import Path

OUT_JSON = Path(__file__).resolve().parent / "bp_financials.json"

# ============================================================
# 1. KEY FINANCIAL ASSUMPTIONS
# ============================================================
VAT_RATE = 0.06          # 现代服务业增值税 6%（一般纳税人测算口径）
SURTAX_RATE = 0.12       # 附加税费（城建7%+教育3%+地方教育2%）= 增值税 * 12%
CIT_RATE = 0.05          # 小型微利企业所得税优惠税率 5%（年应纳税所得额 <= 300万元）
SURPLUS_RATE = 0.10      # 法定盈余公积提取比例 10%（弥补以前年度亏损后按当期净利润提取）
DISCOUNT_RATE = 0.12     # DCF 贴现率 12%

# Initial Commercialization Capital (2028 start, 350,000 RMB)
INIT_FOUNDER_EQUITY = 100000.0
INIT_SEED_FINANCING = 250000.0
INIT_CAPITAL = INIT_FOUNDER_EQUITY + INIT_SEED_FINANCING  # 350,000 RMB

# Initial Capital Allocation Plan (exact sum = 350,000 RMB, incl. 10% emergency reserve)
INIT_CAPITAL_USE = [
    {"item": "产品研发与首期设备（含资本化投入）", "amount": 105000.0, "pct": 30.0, "note": "含6万元首期硬件设备、独立App 2.0跨城升级与数据库建设，以及核心算法和陪伴交互研发"},
    {"item": "核心团队薪酬与云服务储备", "amount": 115000.0, "pct": 32.9, "note": "覆盖2028–2029培育期核心研发、产品与运营人力薪酬社保及前期云与AI接口费用"},
    {"item": "数据更新与市场推广", "amount": 65000.0, "pct": 18.6, "note": "大湾区及重点城市分层样本年度更新、校园毕业季与小红书/B站精准获客"},
    {"item": "日常办公与合规支出", "amount": 30000.0, "pct": 8.5, "note": "众创空间基础办公、隐私安全合规评估、财税代理及知识产权维护"},
    {"item": "不可预见应急储备金（10%）", "amount": 35000.0, "pct": 10.0, "note": "专项留存，应对获客成本波动、API用量突增及经营现金流缓冲"},
]
assert sum(x["amount"] for x in INIT_CAPITAL_USE) == INIT_CAPITAL

# Capex: Fixed Assets (5yr straight-line, 5% residual) & Intangible Assets (5yr straight-line, 0 residual)
FA_Y1_ADD = 20000.0      # 2028 办公与测试设备
FA_Y3_ADD = 30000.0      # 2030 团队扩编设备
FA_RESIDUAL_RATE = 0.05
FA_LIFE = 5

INTANG_Y1_ADD = 40000.0  # 2028 独立App 2.0跨城升级与大湾区基准库资本化
INTANG_LIFE = 5

# ============================================================
# 2. PURE C-END REVENUE DRIVERS (2028-2032, Y1-Y5)
# ============================================================
DRIVERS = [
    {"year": 2028, "active": 3000,   "single_rate": 0.07, "sub_rate": 0.045, "sub_arpu": 112.0},
    {"year": 2029, "active": 18000,  "single_rate": 0.08, "sub_rate": 0.065, "sub_arpu": 120.0},
    {"year": 2030, "active": 50000,  "single_rate": 0.09, "sub_rate": 0.085, "sub_arpu": 128.0},
    {"year": 2031, "active": 110000, "single_rate": 0.09, "sub_rate": 0.095, "sub_arpu": 132.0},
    {"year": 2032, "active": 200000, "single_rate": 0.09, "sub_rate": 0.100, "sub_arpu": 136.0},
]
SINGLE_PRICE = 9.9       # 含税单次付费体验价
RENEWAL_RATE = 0.50      # 年续费率
VAR_SUB_UNIT = 22.0      # 单会员年变动成本（AI API + 云托管 + 支付通道）
VAR_SINGLE_UNIT = 1.5    # 单次未升级用户变动成本
CAC_UNIT = 30.0          # 单新增付费会员获客成本

# ============================================================
# 3. STAFFING & PAYROLL PLAN (Lean Guangzhou Software Startup)
# ============================================================
SOCIAL_SEC_RATE = 0.28   # 企业五险一金附加比例 28%（Y1孵化过渡期按12%，Y2-Y5全职按28%）
PAYROLL_PLAN = {
    2028: [
        ("产品统筹（创始核心·孵化津贴）", 1, 18000, "ADMIN"),
        ("全栈与AI研发（创始核心·孵化津贴）", 1, 24000, "RD"),
        ("内容运营与调研（兼职津贴）", 1, 12000, "SALES"),
    ],
    2029: [
        ("产品与运营统筹（全职CEO）", 1, 42000, "ADMIN"),
        ("全栈与数据/AI研发（全职）", 1, 54000, "RD"),
        ("新媒体内容与用户增长（兼职转全职）", 1, 24000, "SALES"),
    ],
    2030: [
        ("产品与统筹（全职CEO）", 1, 60000, "ADMIN"),
        ("全栈与算法/AI研发（全职）", 1, 78000, "RD"),
        ("内容运营与用户增长（全职）", 1, 48000, "SALES"),
    ],
    2031: [
        ("产品与统筹（CEO）", 1, 84000, "ADMIN"),
        ("全栈与算法/AI研发", 2, 96000, "RD"),
        ("内容运营与增长专员", 1, 66000, "SALES"),
        ("财务与数据合规专员", 1, 60000, "ADMIN"),
    ],
    2032: [
        ("产品与统筹（CEO）", 1, 108000, "ADMIN"),
        ("全栈与算法/AI研发", 3, 114000, "RD"),
        ("内容运营与增长团队", 3, 78000, "SALES"),
        ("财务与数据合规主管", 1, 78000, "ADMIN"),
    ],
}

# Non-payroll Fixed Operating Overheads (RMB/year): (rd_non_payroll, sales_brand_fixed, admin_office_compliance)
NON_PAYROLL_OPEX = {
    2028: (10000.0,  5000.0,  10000.0),   # 众创空间低成本办公、基础云及代理记账
    2029: (18000.0, 12000.0,  18000.0),   # 迭代开发、精准样本更新、基础办公与财税代理
    2030: (32000.0, 22000.0,  28000.0),   # 多城数据采购（广州数据交易所/商业洞察）、独立工位与合规审计
    2031: (65000.0, 48000.0,  52000.0),   # 全国重点城市数据刷新、隐私安全测评、独立办公
    2032: (95000.0, 75000.0,  78000.0),   # 规模化数据更新、法务合规与办公
}

# ============================================================
# 4. MODEL ENGINE
# ============================================================
def run_model(price_mult=1.0, sub_rate_mult=1.0, var_cost_mult=1.0, allow_cash_deficit=False):
    yearly = []
    fa_cost = 0.0
    fa_accum_dep = 0.0
    fa_vintages = []
    intang_cost = 0.0
    intang_accum_amort = 0.0

    paid_in_capital = INIT_CAPITAL
    surplus_reserve = 0.0
    retained_earnings = 0.0
    loss_carryforward = 0.0
    prev_subs = 0

    for idx, d in enumerate(DRIVERS):
        yr = d["year"]
        act = d["active"]
        single_n = int(round(act * d["single_rate"]))
        sub_n = int(round(act * d["sub_rate"] * sub_rate_mult))
        retained_subs = int(round(prev_subs * RENEWAL_RATE))
        new_subs = max(0, sub_n - retained_subs)

        single_price = SINGLE_PRICE * price_mult
        sub_arpu = d["sub_arpu"] * price_mult
        single_gross = round(single_n * single_price, 2)
        sub_gross = round(sub_n * sub_arpu, 2)
        gross_rev = round(single_gross + sub_gross, 2)

        net_rev = round(gross_rev / (1.0 + VAT_RATE), 2)
        output_vat = round(gross_rev - net_rev, 2)
        rd_np, sales_fix, admin_fix = NON_PAYROLL_OPEX[yr]
        cogs_var = round((sub_n * VAR_SUB_UNIT + single_n * VAR_SINGLE_UNIT) * var_cost_mult, 2)

        capex_fa = FA_Y1_ADD if idx == 0 else (FA_Y3_ADD if idx == 2 else 0.0)
        capex_intang = INTANG_Y1_ADD if idx == 0 else 0.0
        if capex_fa > 0:
            fa_cost += capex_fa
            fa_vintages.append((capex_fa, idx))
        if capex_intang > 0:
            intang_cost += capex_intang

        dep = 0.0
        for vcost, sidx in fa_vintages:
            if sidx <= idx < sidx + FA_LIFE:
                dep += vcost * (1.0 - FA_RESIDUAL_RATE) / FA_LIFE
        dep = round(dep, 2)
        fa_accum_dep = round(fa_accum_dep + dep, 2)
        fa_net = round(fa_cost - fa_accum_dep, 2)
        assert fa_net >= 0

        amort = round(INTANG_Y1_ADD / INTANG_LIFE, 2) if idx < INTANG_LIFE else 0.0
        intang_accum_amort = round(intang_accum_amort + amort, 2)
        intang_net = round(intang_cost - intang_accum_amort, 2)
        assert intang_net >= 0

        rd_pay = sales_pay = admin_pay = 0.0
        total_headcount = 0
        payroll_rows = []
        ss_rate = 0.12 if yr == 2028 else SOCIAL_SEC_RATE
        for role, hc, base, dept in PAYROLL_PLAN[yr]:
            total_headcount += hc
            base_tot = hc * base
            ss_tot = round(base_tot * ss_rate, 2)
            tot_p = round(base_tot + ss_tot, 2)
            payroll_rows.append({"role": role, "hc": hc, "base_per": base, "base_tot": base_tot, "ss_tot": ss_tot, "total": tot_p, "dept": dept})
            if dept == "RD":
                rd_pay += tot_p
            elif dept == "SALES":
                sales_pay += tot_p
            else:
                admin_pay += tot_p

        cogs = round(cogs_var + amort, 2)
        cac_cost = round(new_subs * CAC_UNIT, 2)
        sales_exp = round(cac_cost + sales_pay + sales_fix, 2)
        dep_rd = round(dep * 0.5, 2)
        dep_admin = round(dep - dep_rd, 2)
        rd_exp = round(rd_pay + rd_np + dep_rd, 2)
        admin_exp = round(admin_pay + admin_fix + dep_admin, 2)

        vat_payable_yr = output_vat
        surtax = round(vat_payable_yr * SURTAX_RATE, 2)

        gross_profit = round(net_rev - cogs, 2)
        ebit = round(net_rev - cogs - surtax - sales_exp - rd_exp - admin_exp, 2)
        ebt = ebit

        if ebt <= 0:
            cit = 0.0
            loss_carryforward = round(loss_carryforward + (-ebt), 2)
        else:
            offset = min(ebt, loss_carryforward)
            taxable = round(ebt - offset, 2)
            loss_carryforward = round(loss_carryforward - offset, 2)
            cit = round(taxable * CIT_RATE, 2)

        net_profit = round(ebt - cit, 2)

        pre_reserve_re = round(retained_earnings + net_profit, 2)
        if net_profit > 0 and pre_reserve_re > 0:
            distributable_base = min(net_profit, pre_reserve_re)
            add_surplus = round(distributable_base * SURPLUS_RATE, 2)
        else:
            add_surplus = 0.0
        surplus_reserve = round(surplus_reserve + add_surplus, 2)
        retained_earnings = round(pre_reserve_re - add_surplus, 2)

        prev_tax_pay = yearly[-1]["bs"]["tax_payable"] if idx > 0 else 0.0
        prev_payroll_pay = yearly[-1]["bs"]["payroll_payable"] if idx > 0 else 0.0

        tax_payable = round(cit + (vat_payable_yr + surtax) / 12.0, 2)
        tot_base_salary = sum(r["base_tot"] for r in payroll_rows)
        payroll_payable = round(tot_base_salary / 12.0, 2)

        delta_tax_pay = round(tax_payable - prev_tax_pay, 2)
        delta_payroll_pay = round(payroll_payable - prev_payroll_pay, 2)

        ocf = round(net_profit + dep + amort + delta_tax_pay + delta_payroll_pay, 2)
        cf_in_sales = gross_rev
        cf_out_ops = round(cogs_var + rd_np + sales_fix + admin_fix + cac_cost, 2)
        cf_out_emp = round((rd_pay + sales_pay + admin_pay) - delta_payroll_pay, 2)
        cf_out_tax = round((vat_payable_yr + surtax + cit) - delta_tax_pay, 2)
        ocf_direct = round(cf_in_sales - cf_out_ops - cf_out_emp - cf_out_tax, 2)
        assert abs(ocf - ocf_direct) < 0.02, f"OCF mismatch {yr}: {ocf} vs {ocf_direct}"

        icf = round(-(capex_fa + capex_intang), 2)
        fcf_fin = INIT_CAPITAL if idx == 0 else 0.0
        beg_cash = 0.0 if idx == 0 else yearly[-1]["bs"]["cash"]
        net_cf = round(ocf + icf + fcf_fin, 2)
        end_cash = round(beg_cash + net_cf, 2)
        if not allow_cash_deficit:
            assert end_cash > 0, f"Negative cash in {yr}: {end_cash}"

        total_current_assets = end_cash
        total_noncurrent_assets = round(fa_net + intang_net, 2)
        total_assets = round(total_current_assets + total_noncurrent_assets, 2)

        total_liabilities = round(tax_payable + payroll_payable, 2)
        total_equity = round(paid_in_capital + surplus_reserve + retained_earnings, 2)
        total_l_and_e = round(total_liabilities + total_equity, 2)
        assert abs(total_assets - total_l_and_e) < 0.02, f"Unbalanced BS in {yr}: {total_assets} vs {total_l_and_e}"

        fcf_val = round(ocf + icf, 2)

        avg_assets = round((INIT_CAPITAL + total_assets) / 2.0, 2) if idx == 0 else round((yearly[-1]["bs"]["total_assets"] + total_assets) / 2.0, 2)
        avg_equity = round((INIT_CAPITAL + total_equity) / 2.0, 2) if idx == 0 else round((yearly[-1]["bs"]["total_equity"] + total_equity) / 2.0, 2)

        op_margin = round(ebit / net_rev * 100, 2)
        gross_margin = round(gross_profit / net_rev * 100, 2)
        net_margin = round(net_profit / net_rev * 100, 2)
        roe = round(net_profit / avg_equity * 100, 2)
        roa = round(net_profit / avg_assets * 100, 2)
        asset_turnover = round(net_rev / avg_assets, 2)
        current_ratio = round(total_current_assets / total_liabilities, 2)
        cash_ratio = current_ratio
        debt_ratio = round(total_liabilities / total_assets * 100, 2)
        rev_growth = None if idx == 0 else round((net_rev / yearly[-1]["is"]["net_rev"] - 1.0) * 100, 2)
        profit_growth = None if (idx == 0 or yearly[-1]["is"]["net_profit"] <= 0) else round((net_profit / yearly[-1]["is"]["net_profit"] - 1.0) * 100, 2)
        equity_growth = round((total_equity / INIT_CAPITAL - 1.0) * 100, 2) if idx == 0 else round((total_equity / yearly[-1]["bs"]["total_equity"] - 1.0) * 100, 2)

        yearly.append({
            "year": yr,
            "ops": {
                "active": act, "single_n": single_n, "sub_n": sub_n,
                "retained_subs": retained_subs, "new_subs": new_subs,
                "single_price_gross": single_price, "sub_arpu_gross": sub_arpu,
                "single_gross": single_gross, "sub_gross": sub_gross, "gross_rev": gross_rev,
                "total_headcount": total_headcount, "payroll_rows": payroll_rows,
                "payroll_total": round(rd_pay + sales_pay + admin_pay, 2),
                "rd_pay": rd_pay, "sales_pay": sales_pay, "admin_pay": admin_pay,
                "cac_cost": cac_cost, "cogs_var": cogs_var,
                "rd_np": rd_np, "sales_fix": sales_fix, "admin_fix": admin_fix,
            },
            "is": {
                "net_rev": net_rev, "output_vat": output_vat, "cogs": cogs, "gross_profit": gross_profit,
                "surtax": surtax, "sales_exp": sales_exp, "rd_exp": rd_exp, "admin_exp": admin_exp,
                "ebit": ebit, "ebt": ebt, "cit": cit, "net_profit": net_profit,
                "dep": dep, "amort": amort,
                "total_op_cost": round(cogs + surtax + sales_exp + rd_exp + admin_exp, 2),
                "add_surplus": add_surplus,
            },
            "bs": {
                "cash": end_cash, "fa_cost": fa_cost, "fa_accum_dep": fa_accum_dep, "fa_net": fa_net,
                "intang_cost": intang_cost, "intang_accum_amort": intang_accum_amort, "intang_net": intang_net,
                "total_current_assets": total_current_assets, "total_noncurrent_assets": total_noncurrent_assets,
                "total_assets": total_assets,
                "tax_payable": tax_payable, "payroll_payable": payroll_payable,
                "total_liabilities": total_liabilities,
                "paid_in_capital": paid_in_capital, "surplus_reserve": surplus_reserve,
                "retained_earnings": retained_earnings, "total_equity": total_equity,
                "total_l_and_e": total_l_and_e,
            },
            "cf": {
                "cf_in_sales": cf_in_sales, "cf_out_ops": cf_out_ops, "cf_out_emp": cf_out_emp, "cf_out_tax": cf_out_tax,
                "ocf": ocf, "capex_fa": capex_fa, "capex_intang": capex_intang, "icf": icf,
                "fcf_fin": fcf_fin, "net_cf": net_cf, "beg_cash": beg_cash, "end_cash": end_cash,
                "fcf_val": fcf_val,
            },
            "ratios": {
                "gross_margin": gross_margin, "op_margin": op_margin, "net_margin": net_margin,
                "roe": roe, "roa": roa, "asset_turnover": asset_turnover,
                "current_ratio": current_ratio, "cash_ratio": cash_ratio, "debt_ratio": debt_ratio,
                "rev_growth": rev_growth, "profit_growth": profit_growth, "equity_growth": equity_growth,
            }
        })
        prev_subs = sub_n

    # Corporate Finance Project DCF (zero double-counting):
    # t=0: Initial long-term Capex (-60,000); t=1..5: FCF_t = OCF_t - subsequent Capex_t
    cfs_proj = [
        -(FA_Y1_ADD + INTANG_Y1_ADD),
        yearly[0]["cf"]["ocf"],
        yearly[1]["cf"]["ocf"],
        yearly[2]["cf"]["ocf"] - FA_Y3_ADD,
        yearly[3]["cf"]["ocf"],
        yearly[4]["cf"]["ocf"],
    ]
    assert abs(sum(cfs_proj) - (yearly[-1]["bs"]["cash"] - INIT_CAPITAL)) < 0.05
    pv_proj = [round(c / ((1 + DISCOUNT_RATE) ** t), 2) for t, c in enumerate(cfs_proj)]
    npv_5yr = round(sum(pv_proj), 2)

    tv_conservative = round(cfs_proj[-1] * 3.0, 2)
    pv_tv = round(tv_conservative / ((1 + DISCOUNT_RATE) ** 5), 2)
    ev_with_tv = round(npv_5yr + pv_tv, 2)

    def calc_irr(cfs):
        lo, hi = -0.5, 5.0
        for _ in range(120):
            mid = (lo + hi) / 2.0
            v = sum(c / ((1.0 + mid) ** t) for t, c in enumerate(cfs))
            if v > 0:
                lo = mid
            else:
                hi = mid
        return round(mid * 100, 2)

    irr_5yr = calc_irr(cfs_proj)

    cum = 0.0
    pb_static = None
    for t, c in enumerate(cfs_proj):
        prev_c = cum
        cum += c
        if t > 0 and cum >= 0 and pb_static is None:
            pb_static = round((t - 1) + (-prev_c) / c, 2)

    cum_pv = 0.0
    pb_dyn = None
    for t, c in enumerate(pv_proj):
        prev_c = cum_pv
        cum_pv += c
        if t > 0 and cum_pv >= 0 and pb_dyn is None:
            pb_dyn = round((t - 1) + (-prev_c) / c, 2)

    rev_cagr = round(((yearly[-1]["is"]["net_rev"] / yearly[0]["is"]["net_rev"]) ** (1 / 4.0) - 1) * 100, 2)

    return {
        "yearly": yearly,
        "dcf": {
            "discount_rate_pct": DISCOUNT_RATE * 100,
            "cfs_proj": [round(x, 2) for x in cfs_proj],
            "pv_proj": pv_proj,
            "npv_5yr": npv_5yr,
            "tv_conservative": tv_conservative,
            "pv_tv": pv_tv,
            "ev_with_tv": ev_with_tv,
            "irr_5yr": irr_5yr,
            "payback_static": pb_static,
            "payback_dynamic": pb_dyn,
        },
        "rev_cagr_2028_2032": rev_cagr,
    }


def main():
    base = run_model()

    # Unit Economics (Annual Member 128 RMB gross -> 120.75 net of 6% VAT)
    ue_gross_price = 128.0
    ue_net_price = round(128.0 / 1.06, 2)
    ue_var = VAR_SUB_UNIT
    ue_cm_gross = round(ue_gross_price - ue_var, 2)
    ue_cm_net = round(ue_net_price - ue_var, 2)
    ue_cac = CAC_UNIT
    ue_ltv_gross = round(ue_cm_gross / (1 - RENEWAL_RATE), 2)
    ue_ltv_net = round(ue_cm_net / (1 - RENEWAL_RATE), 2)
    ue_ltv_cac_gross = round(ue_ltv_gross / ue_cac, 2)
    ue_ltv_cac_net = round(ue_ltv_net / ue_cac, 2)

    # Static BEP in Y3 (2030)
    y3 = base["yearly"][2]
    y3_fixed_total = round(y3["ops"]["payroll_total"] + y3["ops"]["rd_np"] + y3["ops"]["sales_fix"] + y3["ops"]["admin_fix"] + y3["is"]["dep"] + y3["is"]["amort"], 2)
    y3_var_total = round(y3["ops"]["cogs_var"] + y3["ops"]["cac_cost"] + y3["is"]["surtax"], 2)
    y3_cm_ratio = round(1.0 - y3_var_total / y3["is"]["net_rev"], 4)
    y3_bep_rev = round(y3_fixed_total / y3_cm_ratio, 2)
    y3_bep_subs = math.ceil(y3_bep_rev / (128.0 / 1.06))
    lean_be_subs = math.ceil(35000.0 / (ue_cm_gross - ue_cac))

    # Sensitivity Analysis (+/- 10%)
    base_npv = base["dcf"]["npv_5yr"]
    base_y5_np = base["yearly"][-1]["is"]["net_profit"]
    sensitivity = []
    for label, kw_plus, kw_minus in [
        ("订阅单价/ARPU", {"price_mult": 1.10}, {"price_mult": 0.90}),
        ("会员付费率/销量", {"sub_rate_mult": 1.10}, {"sub_rate_mult": 0.90}),
        ("单会员变动成本", {"var_cost_mult": 1.10}, {"var_cost_mult": 0.90}),
    ]:
        m_p = run_model(**kw_plus)
        m_m = run_model(**kw_minus)
        npv_p, npv_m = m_p["dcf"]["npv_5yr"], m_m["dcf"]["npv_5yr"]
        np_p, np_m = m_p["yearly"][-1]["is"]["net_profit"], m_m["yearly"][-1]["is"]["net_profit"]
        sc_npv = round(((npv_p - base_npv) / base_npv) / 0.10, 2)
        sc_np = round(((np_p - base_y5_np) / base_y5_np) / 0.10, 2)
        sensitivity.append({
            "factor": label,
            "npv_minus10": npv_m, "npv_base": base_npv, "npv_plus10": npv_p,
            "np_minus10": np_m, "np_base": base_y5_np, "np_plus10": np_p,
            "sc_npv": sc_npv, "sc_np": sc_np,
        })

    # 2030 Three-Scenario Stress Test
    scen_2030 = []
    for name, mult, rate_str in [("悲观情景（4.0%）", 4.0 / 8.5, "4.0%"), ("基准情景（8.5%）", 1.0, "8.5%"), ("乐观情景（11.0%）", 11.0 / 8.5, "11.0%")]:
        m = run_model(sub_rate_mult=mult, allow_cash_deficit=True)
        y30 = m["yearly"][2]
        scen_2030.append({
            "name": name, "rate": rate_str, "subs": y30["ops"]["sub_n"],
            "gross_rev": y30["ops"]["gross_rev"], "net_rev": y30["is"]["net_rev"],
            "net_profit": y30["is"]["net_profit"], "end_cash": y30["bs"]["cash"],
        })

    out = {
        "init_capital": {
            "founder": INIT_FOUNDER_EQUITY, "seed": INIT_SEED_FINANCING, "total": INIT_CAPITAL,
            "uses": INIT_CAPITAL_USE,
        },
        "base": base,
        "unit_economics": {
            "gross_price": ue_gross_price, "net_price": ue_net_price, "var_cost": ue_var,
            "cm_gross": ue_cm_gross, "cm_net": ue_cm_net, "cac": ue_cac,
            "renewal_rate": RENEWAL_RATE, "ltv_gross": ue_ltv_gross, "ltv_net": ue_ltv_net,
            "ltv_cac_gross": ue_ltv_cac_gross, "ltv_cac_net": ue_ltv_cac_net,
            "lean_be_subs": lean_be_subs,
            "y3_fixed_total": y3_fixed_total, "y3_cm_ratio_pct": round(y3_cm_ratio * 100, 2),
            "y3_bep_rev": y3_bep_rev, "y3_bep_subs": y3_bep_subs,
        },
        "sensitivity": sensitivity,
        "scenarios_2030": scen_2030,
    }

    OUT_JSON.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")

    print("=== ALL ASSERTIONS PASSED! 3 STATEMENTS BALANCED TO 0.00 RMB ===")
    for y in base["yearly"]:
        print(f"{y['year']}: NetRev={y['is']['net_rev']:10,.2f} | NP={y['is']['net_profit']:10,.2f} | OCF={y['cf']['ocf']:10,.2f} | EndCash={y['bs']['cash']:10,.2f} | Assets={y['bs']['total_assets']:10,.2f} | L+E={y['bs']['total_l_and_e']:10,.2f}")
    print("DCF:", base["dcf"])
    print("UE:", out["unit_economics"])


if __name__ == "__main__":
    main()
