from pathlib import Path
import contextlib,io,runpy,sqlite3
import numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    d=runpy.run_path('run.py')
assert len(d['clean'])==6000 and len(d['df'])==3000
test=d['test']
assert [test.nlargest(100,k).cancelled.sum() for k in ('days_absent','risk')]==[34,60]
assert test.cancelled.sum()==162
assert np.isclose(d['diff'],.04)
for threshold,expected in [(.8,[980,10,2,8]),(.5,[940,50,1,9])]:
    cards=d['cards']
    assert d['confusion_matrix'](cards.fraud,cards.score>=threshold).ravel().tolist()==expected
assert np.allclose(d['pred'],[340,260,420,460])
last=d['last']
assert np.allclose([abs(last.demand-last[x]).mean() for x in ['yesterday','last_week']],[160/7,30/7])
with sqlite3.connect(':memory:') as db:
    rows=[db.execute(q).fetchall() for q in Path('join_demo.sql').read_text().split(';') if q.strip()]
    assert rows[-3:]==[[(300.0,)],[('A017',100.0,3)],[]]
print('All four case checks and SQLite join checks passed.')
print('Top 50 hits:',test.nlargest(50,'risk').cancelled.sum())
