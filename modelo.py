from pathlib import Path
import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score, adjusted_rand_score
from sklearn.decomposition import PCA
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from threadpoolctl import threadpool_limits
BASE=Path(__file__).resolve().parent
COLS=['hora','laboral','pasajeros','buses','retraso']
def main():
    d=pd.read_csv(BASE/'datos.csv')
    assert list(d.columns)==COLS and len(d)==600
    assert not d.isna().any().any()
    assert all(d[c].between(a,b).all() for c,a,b in zip(COLS,[5,0,0,2,0],[22,1,150,9,15]))
    s=StandardScaler(); z=s.fit_transform(d)
    assert np.allclose(z.mean(axis=0),0) and np.allclose(z.std(axis=0),1)
    with threadpool_limits(limits=1):
        models={k:KMeans(n_clusters=k,n_init=20,random_state=42).fit(z) for k in range(2,7)}
        scores={k:silhouette_score(z,m.labels_) for k,m in models.items()}
        k=max(scores,key=scores.get); m=models[k]
        assert len(set(m.labels_))==k and len(m.labels_)==len(d)
        repeat=KMeans(n_clusters=k,n_init=20,random_state=42).fit(z)
        assert np.array_equal(m.labels_,repeat.labels_)
        alt=KMeans(n_clusters=k,n_init=20,random_state=7).fit(z)
        ari=adjusted_rand_score(m.labels_,alt.labels_)
    out=d.assign(grupo=m.labels_); out.to_csv(BASE/'grupos.csv',index=False)
    profile=out.groupby('grupo').agg(n=('hora','size'),**{c:(c,'mean') for c in COLS})
    profile.to_csv(BASE/'perfiles.csv')
    print('Filas:',len(d),'Duplicados de variables:',d.duplicated().sum())
    for j in models: print(f'k={j}: silueta={scores[j]:.4f}, inercia={models[j].inertia_:.2f}')
    print('k elegido:',k,'ARI semilla alternativa:',round(ari,4)); print(profile.round(2).to_string())
    print('Caso nuevo:',m.predict(s.transform(pd.DataFrame([[7,1,100,3,10]],columns=COLS))))
    p=PCA(n_components=2).fit(z); xy=p.transform(z)
    plt.figure(figsize=(7,4)); plt.scatter(xy[:,0],xy[:,1],c=m.labels_,cmap='tab10',s=12); plt.xlabel('Componente 1'); plt.ylabel('Componente 2'); plt.title('Grupos K-means (proyeccion PCA)'); plt.tight_layout(); plt.savefig(BASE/'grupos.png',dpi=150); plt.close()
    print('Varianza PCA:',p.explained_variance_ratio_.sum())
if __name__=='__main__': main()
