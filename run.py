"""Four synthetic teaching cases. Run from this folder with python run.py."""
# %% Setup
from pathlib import Path
import sqlite3, numpy as np, pandas as pd
from sklearn.linear_model import LogisticRegression, LinearRegression
from sklearn.metrics import confusion_matrix, mean_absolute_error
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures
import matplotlib.pyplot as plt
root = Path.cwd()
out = root / 'results'
out.mkdir(exist_ok=True)
# %% Churn. This extract is at payment level, including replayed events.
raw = pd.read_csv('payments.csv')
key = 'payment_id'
assert raw.groupby(key).nunique().max().max() == 1, 'Conflicting duplicate IDs'
clean = raw.drop_duplicates(key)
assert clean.amount.notna().all()
with sqlite3.connect(':memory:') as db:
    clean.to_sql('payments',db,index=False)
    features = pd.read_sql(Path('features.sql').read_text(),db)
customers = pd.read_csv('customers.csv')
df = customers.merge(features,on='customer_id',validate='one_to_one',how='left')
assert df.notna().all().all()
print('Payment rows, distinct payments, customers:',len(raw),len(clean),len(df))
train = df.query("cohort == 'earlier'")
test = df.query("cohort == 'later'").copy()
cols = ['days_absent','change_pct']
model = LogisticRegression(max_iter=1000).fit(train[cols], train.cancelled)
test['risk'] = model.predict_proba(test[cols])[:,1]
for col in ['days_absent','risk']:
    chosen = test.nlargest(100,col)
    print(col, 'hits in 100:',chosen.cancelled.sum())
print('Total later cancellations:',test.cancelled.sum())
test.nlargest(100,'risk').to_csv(out/'review_list.csv',index=False)
print(df.iloc[0].to_dict())
# %% Separate randomised trial. Benefit is measured by assigned group.
trial = pd.read_csv('trial.csv')
g=trial.groupby('group_name').cancelled.agg(['sum','size','mean'])
print(g)
diff=g.loc['usual','mean']-g.loc['call','mean']
se=np.sqrt((g['mean']*(1-g['mean'])/g['size']).sum())
print('Reduction and approximate 95% interval (points):',np.round(100*np.array([diff,diff-1.96*se,diff+1.96*se]),2))
print('Illustrative incremental margin:',round(g.loc['call','size']*(diff*80-2)))
# %% Fraud. Rows are actual classes and columns are predicted classes.
cards=pd.read_csv('transactions.csv')
for threshold in [1.1,.8,.5]:
    tn,fp,fn,tp=confusion_matrix(cards.fraud,cards.score>=threshold,labels=[0,1]).ravel()
    print('Threshold, TN, FP, FN, TP, cost:',threshold,tn,fp,fn,tp,fn*200+fp*5)
    print('accuracy, precision, recall, F1:',(tn+tp)/len(cards),tp/(tp+fp) if tp+fp else 'undefined',tp/(tp+fn),2*tp/(2*tp+fp+fn))
# %% Houses. Predict price in thousands of dollars from area in square metres.
homes=pd.read_csv('homes.csv')
a=homes.query("split=='train'")
b=homes.query("split=='test'")
x=a[['area']]; y=a.price_k
base=np.full(len(b),y.median())
print('Median and test MAE:',y.median(),mean_absolute_error(b.price_k,base))
line=LinearRegression().fit(x,y)
pred=line.predict(b[['area']])
print('Intercept, slope:',line.intercept_,line.coef_)
print('Predictions, MAE:',pred,mean_absolute_error(b.price_k,pred))
print('Training MAE',mean_absolute_error(y,line.predict(x)))
poly=make_pipeline(PolynomialFeatures(7),LinearRegression()).fit((x-120)/70,y)
print('Degree 7 training and test MAE:',mean_absolute_error(y,poly.predict((x-120)/70)),mean_absolute_error(b.price_k,poly.predict((b[['area']]-120)/70)))
grid=pd.DataFrame({'area':np.linspace(50,190,240)})
plt.figure(figsize=(9,5))
plt.scatter(x.area,y,label='Training');plt.scatter(b.area,b.price_k,label='Test')
plt.plot(grid.area,line.predict(grid),label='Linear')
plt.plot(grid.area,poly.predict((grid-120)/70),label='Degree 7')
plt.xlabel('Area (square metres)');plt.ylabel('Price (thousands of dollars)');plt.legend()
plt.tight_layout();plt.savefig(out/'fit.png');plt.close()
# %% Forecasting with rolling one-day origins, actuals available each evening.
sales=pd.read_csv('bakery.csv',parse_dates=['date']).set_index('date').asfreq('D')
sales['yesterday']=sales.demand.shift(1)
sales['last_week']=sales.demand.shift(7)
last=sales.tail(7).copy()
print(last)
for method in ['yesterday','last_week']:
    print(method,mean_absolute_error(last.demand,last[method]))
for buffer in [0,4,8]:
    gap=last.last_week+buffer-last.demand
    print('buffer, leftover, short, cost:',buffer,gap.clip(lower=0).sum(),(-gap).clip(lower=0).sum(),gap.clip(lower=0).sum()+3*(-gap).clip(lower=0).sum())
last.to_csv(out/'forecasts.csv')
