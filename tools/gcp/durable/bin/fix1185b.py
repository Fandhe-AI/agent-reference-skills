O='_/tools/gcp/out/gcp-bigquery/references/'
def rd(g): return open(O+g,encoding='utf-8').read()
E=[]
def inline(g,old,new,note):
    assert rd(g).count(old)==1,(g,old); E.append((g,old,new,note))
def noteonly(g,note): E.append((g,None,None,note))
def fence(g,anchor,reps,adapted,note):
    t=rd(g); assert t.count(anchor)==1,(g,anchor)
    i=t.index(anchor); s=t.rindex('```',0,i); s=t.rindex('\n',0,s)+1; e=t.index('```',i)
    pre=t[:s].rstrip('\n').rsplit('\n',1)[-1]
    assert not pre.startswith('Adapted'),(g,anchor)
    old=t[s:e]; assert t.count(old)==1; new=old
    for a,b in reps:
        assert new.count(a)==1,(g,a); new=new.replace(a,b)
    E.append((g,old,"Adapted (not in the official docs): "+adapted+"\n\n"+new,note))
P='bigqueryml-sql/'
def fence_at(g,lineno,reps,adapted,note):
    t=rd(g); L=t.split('\n'); i=lineno-1
    s=i
    while not L[s].startswith('```'): s-=1
    e=i
    while L[e]!='```': e+=1
    so=sum(len(x)+1 for x in L[:s]); eo=sum(len(x)+1 for x in L[:e])
    pre=L[s-2] if L[s-1]=='' else L[s-1]
    assert not pre.startswith('Adapted'),(g,lineno)
    fx=t[so:eo]; new=fx
    for a,b in reps:
        assert new.count(a)==1,(g,a); new=new.replace(a,b)
    c=so
    while t.count(t[c:eo])>1: c=t.rindex('\n',0,c-1)+1
    old=t[c:eo]; E.append((g,old,t[c:so]+"Adapted (not in the official docs): "+adapted+"\n\n"+new,note))
g=P+'generate-text.md'
A="`MODEL_PARAMS` is written without a leading comma, because it is the only field in its alternative."
N="- Corrected from the official docs: in the syntax for standard tables with Gemini models, partner models and open models, the `MODEL_PARAMS` alternative is written `[, MODEL_PARAMS AS model_params]`; choosing it gives `STRUCT(, ... AS model_params)`. It is written `[MODEL_PARAMS AS model_params]`, as in the Llama and Mistral AI syntax on this page. In the object table syntax the comma stays, because `PROMPT` comes first."
R=[("    |\n    [, MODEL_PARAMS AS model_params]","    |\n    [MODEL_PARAMS AS model_params]")]
fence_at(g,91,R,A,N); fence_at(g,274,R,A,None); fence_at(g,611,R,A,None)
inline(P+'label-encoder.md',"- For information about the supported SQL statements and functions for each\n","",
  "- The source page's last \"What's next\" item stops after \"For information about the supported SQL statements and functions for each\" with no link; it is omitted.")
gp='_/tools/gcp/gen_sqlref.py'; t=open(gp,encoding='utf-8').read()
j=t.index('\n]\n',t.index('SQL_FIXES = ['))
t=t[:j+1]+''.join('    (%r,\n     %r,\n     %r,\n     %r),\n'%x for x in E)+t[j+1:]
open(gp,'w',encoding='utf-8').write(t); print('entries',len(E))
