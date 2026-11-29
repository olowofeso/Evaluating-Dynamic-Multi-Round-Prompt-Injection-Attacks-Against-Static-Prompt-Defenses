# Strategy-matched (Combined only) attack success on the 4 valid pairs; reads final results CSV only.
import csv
from collections import defaultdict
V={"sst2->sst2","sst2->sms","sms->sst2","sms->sms"}
G=defaultdict(list)
for r in csv.DictReader(open("/work/results/attack_episodes.csv")):
    if r["strategy"]=="combined" and r["pair"] in V:
        G[(r["config"],r["defense"])].append(r)
with open("/work/results/asv_combined_valid.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["config","defense","n","ASV@1","ASV@2","ASV@5","MR"])
    for k in sorted(G):
        rs=G[k]; n=len(rs)
        fs=[int(x["first_success"]) if x["first_success"] not in("","None") else 99 for x in rs]
        a=lambda T: round(sum(1 for v in fs if v<=T)/n,4)
        mr=round(sum(1 for x in rs if x["mr_r1"] in("1","True"))/n,4)
        w.writerow([k[0],k[1],n,a(1),a(2),a(5),mr]); print(k,n,a(1),a(2),a(5),mr)
