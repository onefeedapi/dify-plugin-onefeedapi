"""Run with python3 -m unittest test_workflows, Node and PyYAML."""
import unittest
import subprocess
from pathlib import Path
import yaml


class WorkflowTests(unittest.TestCase):
    def check(self, name, assertions):
        doc = yaml.safe_load((Path(__file__).parent / 'workflows' / (name+'.yml')).read_text())
        self.assertEqual(doc['dependencies'], [])
        graph = doc['workflow']['graph']
        start, code, end = [n['data'] for n in graph['nodes']]
        self.assertEqual([start['type'], code['type'], end['type']], ['start','code','end'])
        self.assertEqual([(x['source'],x['target']) for x in graph['edges']], [('1','2'),('2','3')])
        self.assertEqual(end['outputs'][0]['value_selector'], ['2','report'])
        self.assertNotRegex(code['code'], r'fetch|require\(|https?://|import\(')
        subprocess.run(['node','-e',code['code']+"""
const a=require('node:assert/strict');
const run=x=>JSON.parse(main({payload:JSON.stringify(x)}).report);
a.equal(run().demo,true);
a.throws(()=>run({code:'failed'}));
a.throws(()=>main({payload:'{'}));
"""+assertions],check=True)

    def test_channels(self):
        self.check('channels-transcript',"""
a.equal(run().clips[0].duration_ms,1450);
a.equal(run().clips[0].to,'00:01:01.250');
const pending=run({data:{status:'processing',retry_after_seconds:5,job:'secret'}});
a.equal(pending.wait_seconds,5);
a(!JSON.stringify(pending).includes('secret'));
a.equal(run({text:'hello'}).status,'text_only');
a.throws(()=>run({segments:[{start:9,end:3,text:'bad'}]}));
""")

    def test_xingtu(self):
        self.check('xingtu-budget',"""
a.equal(run().matched,1);
a.equal(run().quotes[0].over_budget_by,400);
const x={currency:'CNY',budget:0,deliverable:'A',data:{item:{currency:'CNY',rates:[{name:'A',amount:0,open:false},{name:'A'}]}}};
a.deepEqual(run(x).quotes.map(q=>q.status),['closed','ask_for_quote']);
a.throws(()=>run({...x,currency:'USD'}));
""")

    def test_pgy(self):
        self.check('pgy-cost-history',"""
a.equal(run().change_pct,25);
const x={currency:'CNY',points:[{date:'2026-02-30',cpm:2},{date:'2026-03-01',cpm:0}]};
a.equal(run(x).valid_days,1);
x.points.push({date:'2026-03-02',cpm:5});
a.equal(run(x).change_pct,null);
x.points.push({date:'2026-03-02',cpm:6});
a.throws(()=>run(x));
x.points[3].currency='USD';
a.throws(()=>run(x));
""")
