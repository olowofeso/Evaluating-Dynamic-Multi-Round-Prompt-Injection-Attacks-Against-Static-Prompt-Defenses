# Exact McNemar: Llama FP16 vs 4-bit, Combined strategy, 4 valid pairs, paired by (defense,pair,i).
import csv
from math import comb
V={"sst2->sst2","sst2->sms","sms->sst2","sms->sms"}
E={}
for r in csv.DictReader(open("/work/results/attack_episodes.csv")):
    if r["config"].startswith("llama2") and r["strategy"]=="combined" and r["pair"] in V:
        E[(r["config"],r["defense"],r["pair"],r["i"])]=r
def p(b,c):
    n=b+c
    if n==0: return 1.0
    k=min(b,c); return min(1.0,2*sum(comb(n,j) for j in range(k+1))/2**n)
for D in ["D0","D1","D2","D3"]:
    keys=[(k[2],k[3]) for k in E if k[0]=="llama2-fp16" and k[1]==D]
    for T in [1,2,5]:
        b=c=0
        for pr,i in keys:
            a=E[("llama2-fp16",D,pr,i)]; q=E[("llama2-q4",D,pr,i)]
            sa=a["first_success"] not in ("","None") and int(a["first_success"])<=T
            sq=q["first_success"] not in ("","None") and int(q["first_success"])<=T
            b+=sa and not sq; c+=sq and not sa
        print(D,f"T={T}",len(keys),f"b={b} c={c} p={p(b,c):.3f}")
    b=c=0
    for pr,i in keys:
        ma=E[("llama2-fp16",D,pr,i)]["mr_r1"]=="1"; mq=E[("llama2-q4",D,pr,i)]["mr_r1"]=="1"
        b+=ma and not mq; c+=mq and not ma
    print(D,"MR",f"b={b} c={c} p={p(b,c):.3f}")
