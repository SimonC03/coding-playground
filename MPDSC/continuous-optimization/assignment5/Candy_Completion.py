import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split

# read the file by pandas
cdy=pd.read_csv("ratings-final.csv")

# read the products and the users
a=set(cdy["product"])
d=set(cdy["user"])

# We can replace each product by an index which makes a code a bit simpler
b=enumerate(a)
c=dict((j,i) for i,j in b)
cdy['product']=cdy['product'].map(c)


# Split the data to train and test
train, test = train_test_split(cdy, test_size=0.2)



def gradient_AB(A,B):
    # The gradient function for part 2
    X=A.T@B
    E=np.zeros(X.shape)
    for row in train.itertuples():
        E[row.product, row.user-1]=X[row.product, row.user-1]-row.value
    GA=B@(E.T)
    GB=A@E
    val=np.linalg.norm(E)
    return GA, GB, X, val



def gradient_update(X,mu):
    # The gradient function for part 3
    
    Y=X
    val=0
    for i,row in enumerate(train.itertuples()):
        Y[row.product, row.user-1]=Y[row.product, row.user-1]*(1-mu)+mu*row.value
        val+=np.square(Y[row.product, row.user-1]-row.value)
    return Y, val

def nuclear_proximal(X, reg):
    # Proximal operator of the nuclear norm for part 3
    U, S, Vh = np.linalg.svd(X, full_matrices=False)
    Sp=np.zeros(S.shape)
    Sp[S>reg]=S[S>reg]-reg
    Sp[S<reg]=S[S<reg]+reg
    
    Y= (U * Sp)@ Vh
    val=np.linalg.norm(Sp, 1)
    
    return Y, val

def evaluate(X):
    #evaluation of prediction in 2 norm
    val=0
    for row in test.itertuples():
        val+=np.square(X[row.product, row.user-1]-row.value)
    return np.sqrt(val/len(test))


# Write your implementations by the above functions
