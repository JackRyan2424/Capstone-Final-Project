"""CROX FCFF model. Python standard library; amounts USD millions.
No network or legacy-project imports. inputs.json contains facts and estimates.
"""
from pathlib import Path
import json, math
from datetime import date
from copy import deepcopy
ROOT=Path(__file__).resolve().parent
DATA=json.loads((ROOT/'inputs.json').read_text(encoding='utf-8'))
ASSETS=('cash','ar','inventory','tax_receivable','other_receivables','prepaids','ppe','intangibles','goodwill','deferred_tax_assets','restricted_cash','rou','other_assets')
LIABILITIES=('ap','accrued','tax_payable','lease_current','deferred_tax_liabilities','long_tax_payable','debt','lease_long','other_liabilities')
WC=('ar','inventory','other_receivables','prepaids')
CASES={
 'base':dict(crocs=[.03,.03,.025,.025,.025],heydude=[0,.01,.02,.025,.025],gm=.575,sga_gp=DATA['ratios']['sga_gp'],wacc_shift=0,g=.025,roic=.15),
 'downside':dict(crocs=[-.02,-.01,0,.01,.01],heydude=[-.15,-.10,-.05,0,0],gm=.55,sga_gp=.66,wacc_shift=.015,g=.015,roic=.10),
 'upside':dict(crocs=[.05,.05,.04,.03,.03],heydude=[.03,.04,.04,.03,.03],gm=.59,sga_gp=.60,wacc_shift=-.005,g=.025,roic=.18)
}
def gap(r):return sum(r[k] for k in ASSETS)-sum(r[k] for k in LIABILITIES)-r['equity']
def cost_of_capital(data=DATA):
 m=data['market'];tax=data['ratios']['tax_rate'];equity=m['price']*m['basic_shares'];debt=m['debt_fair']
 beta=m['unlevered_beta']*(1+(1-tax)*debt/equity)
 ke=m['rf']+beta*m['erp'];kd=m['rf']+m['debt_spread'];we=equity/(equity+debt)
 return dict(equity=equity,debt=debt,beta=beta,ke=ke,kd=kd,equity_weight=we,debt_weight=1-we,wacc=we*ke+(1-we)*kd*(1-tax))

def period(p,revenue,gp,sga,end_revenue,end_cogs,capex,amort,year,fraction=1):
 a=DATA['ratios'];r=dict(p,year=year)
 r.update(revenue=revenue,gross_profit=gp,cogs=revenue-gp,sga=sga,ebit=gp-sga)
 r['interest']=DATA['market']['debt_face']*cost_of_capital()['kd']*fraction
 r['pretax']=r['ebit']-r['interest'];r['tax']=max(r['pretax'],0)*a['tax_rate'];r['net_income']=r['pretax']-r['tax']
 r['depreciation']=p['ppe']*a['dep_ppe_ratio']*fraction
 r['amortization']=min(amort,p['intangibles']);r['capex']=capex
 r['ppe']=p['ppe']+capex-r['depreciation'];r['intangibles']=p['intangibles']-r['amortization']
 r['ar']=end_revenue*a['ar_sales'];r['inventory']=end_cogs*a['inventory_days']/365
 r['other_receivables']=end_revenue*a['other_receivables_sales'];r['prepaids']=end_revenue*a['prepaids_sales']
 r['ap']=end_cogs*a['ap_cogs'];r['accrued']=end_revenue*a['accrued_sales']
 r['change_nwc']=sum(r[k]-p[k] for k in WC)-(r['ap']-p['ap'])-(r['accrued']-p['accrued'])
 r['cfo']=r['net_income']+r['depreciation']+r['amortization']-r['change_nwc'];r['cfi']=-capex
 r['fcfe']=r['cfo']-capex;r['distribution']=max(r['fcfe'],0);r['cff']=-r['distribution']
 r['cash']=p['cash']+r['cfo']+r['cfi']+r['cff'];r['equity']=p['equity']+r['net_income']-r['distribution']
 r['operating_tax']=max(r['ebit'],0)*a['tax_rate'];r['nopat']=r['ebit']-r['operating_tax']
 r['fcff']=r['nopat']+r['depreciation']+r['amortization']-capex-r['change_nwc']
 r['total_assets']=sum(r[k] for k in ASSETS);r['total_liabilities']=sum(r[k] for k in LIABILITIES);r['balance_gap']=gap(r)
 check_period(p,r)
 return r

def check_period(p,r):
 if not all(math.isfinite(v) for v in r.values() if isinstance(v,(int,float))):raise ValueError('Non-finite financial input/output')
 for name,value in [('balance sheet',gap(r)),('cash rollforward',r['cash']-p['cash']-r['cfo']-r['cfi']-r['cff']),('equity rollforward',r['equity']-p['equity']-r['net_income']+r['distribution']),('FCFF/FCFE',r['fcff']-r['fcfe']-r['interest']+r['operating_tax']-r['tax'])]:
  if abs(value)>1e-7:raise AssertionError(name+' does not reconcile')
 if r['cash']<DATA['ratios']['minimum_cash']-1e-7:raise ValueError('Liquidity failure: funding/dilution must be modeled before valuation')
 if min(r['ppe'],r['intangibles'])<0:raise ValueError('Negative asset balance')

def forecast(case='base',growth_shift=0,gm_shift=0):
 a=DATA['ratios'];c=deepcopy(CASES[case]);c['gm']+=gm_shift
 if not 0<c['gm']<1 or any(g+growth_shift<=-1 for g in c['crocs']+c['heydude']):raise ValueError('Invalid operating driver')
 p=deepcopy(DATA['opening']);h=DATA['h1'];b=DATA['brands_2025'];core=b['crocs']*1.025;hd=b['heydude']*.97;annual=core+hd
 # July guidance midpoints for brand revenue; analyst margin forecast below adjusted guidance.
 gp=annual*.575;sga=gp*a['sga_gp']
 half=period(p,annual-h['revenue'],gp-h['gross_profit'],sga-h['sga'],annual,annual-gp,75-h['capex'],a['amortization'][0]/2,'H2 2026',.5)
 half.update(crocs_revenue=core-1767.853,heydude_revenue=hd-333.072)
 asof=date.fromisoformat(DATA['as_of']);last=date(2026,12,31);start=date(2026,6,30)
 remaining=(last-asof).days/(last-start).days
 opening={k:p[k]+(half[k]-p[k])*(1-remaining) for k in ASSETS+LIABILITIES+('equity',)}
 stub=dict(half,year='Remaining 2026')
 flows=('revenue','crocs_revenue','heydude_revenue','gross_profit','cogs','sga','ebit','interest','pretax','tax','net_income','depreciation','amortization','capex','change_nwc','cfo','cfi','fcfe','distribution','cff','operating_tax','nopat','fcff')
 for key in flows:stub[key]*=remaining
 check_period(opening,stub)
 rows=[stub];p=half
 for i,year in enumerate(range(2027,2032)):
  core*=1+c['crocs'][i]+growth_shift;hd*=1+c['heydude'][i]+growth_shift;revenue=core+hd;gp=revenue*c['gm']
  amort=(a['amortization'][1:]+[13.0])[i]
  r=period(p,revenue,gp,gp*c['sga_gp'],revenue,revenue-gp,revenue*a['capex_sales'],amort,year)
  r.update(crocs_revenue=core,heydude_revenue=hd);rows.append(r);p=r
 return dict(opening=opening,half_year=half,rows=rows,remaining_fraction=remaining,case=c)

def value(flows,nopat,wacc,g,roic,bridge,shares,times):
 vals=list(flows)
 if len(vals)!=len(times) or not vals or not all(math.isfinite(x) for x in vals+[nopat,wacc,g,roic,shares]+times+list(bridge.values())):raise ValueError('Require finite matching cash flows and times')
 if not 0<=g<wacc or roic<=g or shares<=0 or nopat<=0 or any(t<=0 for t in times):raise ValueError('Invalid terminal, discount or share input')
 explicit=sum(v/(1+wacc)**t for v,t in zip(vals,times))
 terminal_cf=nopat*(1+g)*(1-g/roic);terminal=terminal_cf/(wacc-g);pv=terminal/(1+wacc)**times[-1]
 ev=explicit+pv;equity=ev+bridge['cash']-bridge['debt']-bridge['interest']-bridge['tax_reserve']
 return dict(explicit_pv=explicit,terminal_fcff=terminal_cf,terminal_value=terminal,terminal_pv=pv,terminal_share=pv/ev,enterprise_value=ev,equity_value=equity,price=equity/shares,shares=shares,**bridge)

def run(case='base',growth_shift=0,gm_shift=0,wacc=None,g=None,roic=None,tax_reserve=None,shares=None):
 f=forecast(case,growth_shift,gm_shift);c=f['case'];m=DATA['market'];w=cost_of_capital()['wacc']+c['wacc_shift'] if wacc is None else wacc;g=c['g'] if g is None else g;roic=c['roic'] if roic is None else roic
 shares=m['basic_shares']+m['dilution_proxy'] if shares is None else shares
 bridge=dict(cash=max(0,f['opening']['cash']-DATA['ratios']['minimum_cash']),debt=m['debt_fair'],interest=m['accrued_interest'],tax_reserve=DATA['opening']['long_tax_payable'] if tax_reserve is None else tax_reserve)
 times=[(date(y,12,31)-date.fromisoformat(DATA['as_of'])).days/365 for y in range(2026,2032)]
 v=value([r['fcff'] for r in f['rows']],f['rows'][-1]['nopat'],w,g,roic,bridge,shares,times)
 return dict(**f,wacc=w,g=g,roic=roic,times=times,valuation=v)

def reverse_dcf(target):
 lo,hi=-.10,.15
 if not run(growth_shift=lo)['valuation']['price']<=target<=run(growth_shift=hi)['valuation']['price']:raise ValueError('Target outside reverse-DCF bracket')
 for _ in range(60):
  mid=(lo+hi)/2
  if run(growth_shift=mid)['valuation']['price']<target:lo=mid
  else:hi=mid
 shift=(lo+hi)/2;r=run(growth_shift=shift)
 return dict(common_annual_growth_shift=shift,price=r['valuation']['price'],revenue_2031=r['rows'][-1]['revenue'],crocs_growth=[g+shift for g in CASES['base']['crocs']],heydude_growth=[g+shift for g in CASES['base']['heydude']])

def peers():
 m=DATA['market'];rows=[]
 entries=[dict(ticker='CROX',price=m['price'],shares=m['basic_shares'],cash=DATA['opening']['cash'],debt=m['debt_face'],nci=0,contingent=0,sales=DATA['historical']['2025']['revenue'],eps=-1.50,fiscal_end='2025-12-31')]+DATA['peers']
 for p in entries:
  equity=p['price']*p['shares'];ev=equity+p['debt']+p['nci']+p['contingent']-p['cash']
  rows.append(dict(**p,equity=equity,ev=ev,ev_sales=ev/p['sales'],price_sales=equity/p['sales'],pe=p['price']/p['eps'] if p['eps']>0 else None))
 return rows

def action(price,base,downside=False):
 if downside:return 'Do not initiate until operating evidence improves'
 return 'Eligible to initiate subject to evidence triggers' if price<=.8*base else 'Watch/defer'
