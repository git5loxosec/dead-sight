from geo import *
from scipy.sparse.csgraph import connected_components
from scipy.sparse import coo_matrix
def parts(j):
 x,i=mesh(blocks[j]);v=np.unique(x,axis=0,return_inverse=True)[1].flatten()[i]
 n,g=connected_components(coo_matrix((np.ones(v.size),(v.flatten(),np.roll(v,1,axis=1).flatten())),shape=(v.max()+1,)*2),directed=False)
 for k in range(n):
  ids=np.where(g[v[:,0]]==k)[0];t=x[i[ids]]
  yield ids,t.min((0,1)),t.max((0,1))
if __name__=='__main__':
 for j in [42,9,10,41,39,40]:
  for ids,a,b in parts(j):
   if max(b-a)>.46:print(j,len(ids),*np.round(np.r_[a,b],2))
