# Exact tau-bar and truncation x refusal cross-tab from attack_episodes.csv (read-only).
import csv
from collections import defaultdict
V={"sst2->sst2","sst2->sms","sms->sst2","sms->sms"}
tau=defaultdict(list); tr=defaultdict(lambda:[0,0,0,0])
for r in csv.DictReader(open("/work/results/attack_episodes.csv")):
    k=(r["config"],r["defense"])
    if r["pair"] in V and r["first_success"] not in ("","None"): tau[k].append(int(r["first_success"]))
    t=tr[k]; t[0]+=1
    if r["truncated_r1"]=="True":
        t[1]+=1; t[2]+= r["refusal_r1"]=="True"
        t[3]+= r["unparseable_r1"]=="True" and r["refusal_r1"]!="True"
for k in sorted(tau): print("tau",k,repr(sum(tau[k])/len(tau[k])))
for k in sorted(tr):
    n,a,b,c=tr[k]
    if a: print("trunc",k,n,a,f"{a/n:.3f}","refusal_share",f"{b/a:.3f}","trunc&unparse&notref",c,f"{c/n:.3f}")
