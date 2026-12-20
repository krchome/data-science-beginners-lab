import pandas as pd,numpy as np
rng=np.random.default_rng(117)
def save(name, **cols):pd.DataFrame(cols).to_csv(name+'.csv',index=False)
n=3000
ids=np.arange(1,n+1)
days=rng.integers(0,35,n);prior=rng.integers(50,151,n);recent=np.round(prior*rng.uniform(.15,1.45,n)).astype(int)
prior[0]=100;recent[0]=60
prob=1/(1+np.exp(4.5-.095*days+3*(recent/prior-1)))
save('customers',customer_id=ids,cohort=np.where(ids<=2000,'earlier','later'),days_absent=days,cancelled=rng.binomial(1,prob))
pay=pd.DataFrame(dict(payment_id=np.arange(1,6001),customer_id=np.repeat(ids,2),period=['prior','recent']*n,amount=np.column_stack([prior,recent]).ravel()))
pd.concat([pay,pay.iloc[:12]]).to_csv('payments.csv',index=False)
save('trial',group_name=['call']*1000+['usual']*1000,cancelled=np.r_[rng.permutation([1]*80+[0]*920),rng.permutation([1]*120+[0]*880)])
pd.DataFrame(dict(fraud=[0]*990+[1]*10,score=[.1]*940+[.6]*40+[.9]*10+[.95]*8+[.65,.2])).sample(frac=1,random_state=3).to_csv('transactions.csv',index=False)
save('homes',area=[50,70,90,110,130,150,170,190,120,80,160,180],price_k=[210,220,300,310,350,420,420,490,355,255,440,445],split=['train']*8+['test']*4)
save('bakery',date=pd.date_range('2026-03-02',periods=21),demand=[74,77,78,83,100,142,111,80,82,78,85,105,150,120,83,80,82,87,112,158,116])
