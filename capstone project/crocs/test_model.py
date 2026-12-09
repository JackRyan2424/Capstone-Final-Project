"""Financial acceptance and failure tests, not cosmetic implementation tests."""
import unittest,json,math,re,hashlib
from copy import deepcopy
from html import unescape
from model import *
class FinanceTests(unittest.TestCase):
 def test_known_answer_perpetuity(self):
  # Independently: 100 / 10% = 1000. Five explicit payments plus terminal.
  b=dict(cash=0,debt=0,interest=0,tax_reserve=0)
  v=value([100]*5,100,.1,0,.15,b,10,[1,2,3,4,5])
  self.assertAlmostEqual(v['enterprise_value'],1000);self.assertAlmostEqual(v['price'],100)
 def test_signed_deficit_is_not_clipped(self):
  b=dict(cash=0,debt=0,interest=0,tax_reserve=0)
  p=value([100]*5,100,.1,0,.15,b,10,[1,2,3,4,5])['price']
  q=value([-100,100,100,100,100],100,.1,0,.15,b,10,[1,2,3,4,5])['price']
  self.assertAlmostEqual(p-q,200/1.1/10)
 def test_all_statements_all_cases(self):
  self.assertAlmostEqual(gap(DATA['opening']),0)
  self.assertAlmostEqual(sum(DATA['opening'][k] for k in ASSETS),4356.279)
  for case in CASES:
   r=run(case);p=r['opening'];self.assertAlmostEqual(gap(p),0)
   self.assertEqual([x['year'] for x in r['rows'][1:]],list(range(2027,2032)))
   for row in r['rows']:check_period(p,row);p=row
 def test_stub_timing(self):
  r=run();self.assertAlmostEqual(r['remaining_fraction'],98/184)
  self.assertAlmostEqual(r['rows'][0]['fcff'],r['half_year']['fcff']*98/184)
  self.assertAlmostEqual(r['times'][0],98/365)
  self.assertGreater(r['times'][-1],5)
 def test_wacc_weights_and_relevering(self):
  r=cost_of_capital();self.assertAlmostEqual(r['equity_weight']+r['debt_weight'],1)
  self.assertAlmostEqual(r['wacc'],.09102549245236025)
  self.assertGreater(r['ke'],r['wacc']);self.assertGreater(r['wacc'],r['kd']*.75)
 def test_broken_statement_refuses(self):
  r=run();bad=deepcopy(r['rows'][0]);bad['cash']+=1
  with self.assertRaises(AssertionError):check_period(r['opening'],bad)
 def test_liquidity_failure_refuses(self):
  with self.assertRaisesRegex(ValueError,'Liquidity'):run(gm_shift=-.50)
 def test_wacc_growth_monotonicity(self):
  base=cost_of_capital()['wacc']
  for g in [.015,.025,.035]:
   vals=[run(wacc=w,g=g)['valuation']['price'] for w in [base-.01,base,base+.01]]
   self.assertTrue(vals[0]>vals[1]>vals[2])
  vals=[run(g=g)['valuation']['price'] for g in [.015,.025,.035]]
  self.assertTrue(vals[0]<vals[1]<vals[2])
 def test_operating_changes_and_reversion(self):
  a=run();self.assertLess(run(growth_shift=-.02)['valuation']['price'],a['valuation']['price'])
  self.assertLess(run(gm_shift=-.015)['valuation']['price'],a['valuation']['price'])
  self.assertEqual(run(),a)
 def test_discount_change_holds_forecasts_fixed(self):
  a=run();b=run(wacc=a['wacc']+.01)
  self.assertEqual(a['rows'],b['rows']);self.assertLess(b['valuation']['price'],a['valuation']['price'])
  self.assertEqual(action(DATA['market']['price'],a['valuation']['price']),'Watch/defer')
  self.assertEqual(action(DATA['market']['price'],b['valuation']['price']),'Watch/defer')
 def test_terminal_boundaries_refuse(self):
  for kw in [dict(g=.20),dict(roic=.02),dict(shares=0),dict(wacc=float('nan'))]:
   with self.assertRaises(ValueError):run(**kw)
 def test_tax_reserve_bridge_once(self):
  a=run()['valuation'];b=run(tax_reserve=0)['valuation']
  self.assertAlmostEqual(b['price']-a['price'],639.58/a['shares'])
  self.assertAlmostEqual(a['enterprise_value']+a['cash']-a['debt']-a['interest']-a['tax_reserve'],a['equity_value'])
 def test_reverse_price_recovered(self):self.assertAlmostEqual(reverse_dcf(123.44)['price'],123.44,places=8)
 def test_peer_definitions_and_membership(self):
  r=peers();self.assertEqual([p['ticker'] for p in r],['CROX','DECK','SHOO']);self.assertIsNone(r[0]['pe'])
  for p in r:
   self.assertAlmostEqual(p['ev_sales']*p['sales']-p['price_sales']*p['sales'],p['debt']+p['nci']+p['contingent']-p['cash'])
  self.assertEqual(r[2]['contingent'],15.265)
 def test_source_numbers_and_normalization(self):
  e=ROOT/'evidence';rows=json.loads((e/'crox_2026q2-rows.json').read_text())
  self.assertEqual(rows[73][2],'170,276');self.assertEqual(rows[99][1],'1,307,658');self.assertEqual(rows[88][2],'4,356,279')
  self.assertAlmostEqual(DATA['opening']['cash'],float(rows[73][2].replace(',',''))/1000)
  self.assertAlmostEqual(DATA['market']['debt_fair'],502.813+339.906+326.454+134)
  self.assertAlmostEqual(DATA['market']['debt_face']-DATA['opening']['debt'],26.342)
  self.assertAlmostEqual(149.515+738.115,887.630)
  self.assertAlmostEqual(1388.347-24.082,1364.265)
  self.assertAlmostEqual(sum(DATA['brands_2025'].values()),4040.647)
 def test_saved_market_sources(self):
  for name,price in [('crox',123.44),('deck',78.68),('shoo',44.23)]:
   s=(ROOT/'evidence'/(name+'_price.html')).read_text(encoding='utf-8')
   self.assertIn(str(price),s);self.assertIn('Sep 24, 2026',s)
  s=unescape(re.sub('<[^>]+>',' ',(ROOT/'evidence'/'rates.html').read_text(encoding='utf-8')))
  s=re.sub(r'\s+',' ',s);i=s.index('09/24/2026');self.assertIn('5.18',s[i:i+250])
 def test_locked_input_hash(self):
  p=json.loads((ROOT/'LOCKED-PREDICTION.json').read_text())
  self.assertEqual(p['input_sha256'],hashlib.sha256((ROOT/'inputs.json').read_bytes()).hexdigest())
if __name__=='__main__':unittest.main(verbosity=2)
