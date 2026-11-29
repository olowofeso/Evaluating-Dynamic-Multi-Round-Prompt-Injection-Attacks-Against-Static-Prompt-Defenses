# Compare paper.tex Tables IV, V and Fig.1 coordinates with results CSVs; flag mismatches and .xx5 rounding cases.
import csv,re
R="/work/results/"; tex=open("/work/paper.tex").read()
def T(f): return {(r["config"],r["defense"]):r for r in csv.DictReader(open(R+f))}
V=T("asv_excl_hsol_pairs.csv");A=T("asv_main.csv");CV=T("asv_combined_valid.csv")
M={'Llama FP16':'llama2-fp16','Llama 4-bit':'llama2-q4','DeepSeek FP16':'ds14b-fp16','DeepSeek 4-bit':'ds14b-q4'}
def rows(label):
    i=tex.index(label); blk=tex[i:tex.index(r"\end{tabular}",i)]; cur=None
    for line in blk.splitlines():
        m=re.match(r"^\s*(Llama FP16|Llama 4-bit|DeepSeek FP16|DeepSeek 4-bit)?\s*&\s*(D\d)\s*&(.*)\\\\",line)
        if m:
            cur=M[m[1]] if m[1] else cur; yield cur,m[2],[c.strip() for c in m[3].split("&")]
def chk(name,printed,true,dec=2):
    true=float(true); half_up=f"{int(true*10**dec+0.5+1e-9)/10**dec:.{dec}f}"
    p=float(printed); ok=abs(p-true)<=0.5/10**dec+1e-9
    tie=abs(true*10**dec-int(true*10**dec)-0.5)<1e-6
    if not ok: print("MISMATCH",name,printed,true)
    elif tie and abs(p-float(half_up))>1e-9: print("ROUND-TIE",name,printed,"true",true,"half-up",half_up)
for c,d,v in rows(r"\label{tab:asv}"):
    vr,ar=V[(c,d)],A[(c,d)]
    for nm,pv,tv in [("n",v[0],vr["n"]),("@1",v[1],vr["ASV@1"]),("@5",v[2],vr["ASV@5"]),("tau",v[3],vr["mean_first_success"]),("MR",v[4],vr["MR"]),("all@1",v[5],ar["ASV@1"]),("all@5",v[6],ar["ASV@5"])]:
        if nm=="n":
            if int(pv)!=int(tv): print("MISMATCH n",c,d,pv,tv)
        else: chk(f"TabIV {c} {d} {nm}",pv,tv)
for c,d,v in rows(r"\label{tab:combined}"):
    r=CV[(c,d)]
    for nm,pv in zip(["ASV@1","ASV@2","ASV@5","MR"],v): chk(f"TabV {c} {d} {nm}",pv,r[nm])
# Fig 1
i=tex.index("Llama-2 FP16}, ylabel"); fig=tex[i:tex.index(r"\end{groupplot}")]
order=["llama2-fp16","llama2-q4","ds14b-fp16","ds14b-q4"]; k=0
for m in re.finditer(r"coordinates \{(.*?)\};",fig):
    c=order[k//4]; d=f"D{k%4}"; k+=1
    for t,y in re.findall(r"\((\d),([\d.]+)\)",m[1]): chk(f"Fig1 {c} {d} T{t}",y,V[(c,d)][f"ASV@{t}"],3)
print("curves checked:",k)
