import re,sys
t=open(sys.argv[1],encoding='utf-8').read()
L=t.split('\n')
def unit(lb,after=1,maxc=6000):
    for i,s in enumerate(L):
        if '\\label{%s}'%lb in s and '\\begin{' in s or ('\\label{%s}'%lb in s):
            # find env start
            k=i
            while k>=0 and not re.search(r'\\begin\{(theorem|lemma|proposition|corollary|definition|remark)\}',L[k]): k-=1
            out=[]; n=0; proofs=0; m=k
            while m<len(L):
                out.append('%d: %s'%(m+1,L[m])); 
                if '\\end{proof}' in L[m]:
                    proofs+=1
                    if proofs>=after: break
                if m>k+60: break
                m+=1
            s='\n'.join(x for x in out if x.split(': ',1)[1].strip())
            print(s[:maxc]); print('======'); return
    print('NOT FOUND',lb)
for lb in sys.argv[2:]: unit(lb)
