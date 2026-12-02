"""Train and evaluate a baseline on synthetic data only."""
import json
from pathlib import Path
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import average_precision_score, roc_auc_score, classification_report
import joblib

def main():
    rng = np.random.default_rng(42)
    n = 20000
    x = np.column_stack([rng.lognormal(6, 1.5, n), rng.poisson(2,n),
                         rng.binomial(1,.2,n), rng.binomial(1,.1,n)])
    logits = -5 + .7*np.log1p(x[:,0]/1000) + .5*x[:,1] + 1.2*x[:,2] + 1.5*x[:,3]
    y = rng.binomial(1,1/(1+np.exp(-logits)))
    x[:,0] = np.log1p(x[:,0])
    xt,xv,yt,yv = train_test_split(x,y,test_size=.25,random_state=42,stratify=y)
    model = LogisticRegression(max_iter=1000).fit(xt,yt)
    scores = model.predict_proba(xv)[:,1]
    print(json.dumps({"dataset":"synthetic","test_samples":len(yv),
        "roc_auc":roc_auc_score(yv,scores),"average_precision":average_precision_score(yv,scores),
        "classification":classification_report(yv,model.predict(xv),output_dict=True,zero_division=0)},indent=2))
    Path("artifacts").mkdir(exist_ok=True)
    joblib.dump(model,"artifacts/risk-model.joblib")

if __name__ == "__main__":
    main()
