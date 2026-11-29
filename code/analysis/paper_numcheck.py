# Recompute every number quoted in paper.tex from results/*.csv (read-only).
import csv,json
from math import comb
R="/work/results/"
def L(f): return list(csv.DictReader(open(R+f)))
C=["llama2-fp16","llama2-q4","ds14b-fp16","ds14b-q4"]; D=["D0","D1","D2","D3"]
def tab(f,key=("config","defense")):
    return {tuple(r[k] for k in key):r for r in L(f)}
V=tab("asv_excl_hsol_pairs.csv"); A=tab("asv_main.csv"); CV=tab("asv_combined_valid.csv"); CA=tab("asv_combined_only.csv")
S=tab("asv_by_strategy.csv",("config","defense","strategy")); P=tab("asv_by_pair.csv",("config","defense","pair"))
f=lambda x:f"{float(x):.3f}"
print("== VALID pooled (Fig1/TabIV): n ASV1..5 tau MR")
for c in C:
  for d in D:
    r=V[(c,d)]; print(c,d,r["n"],*[f(r[f"ASV@{t}"]) for t in range(1,6)],r["mean_first_success"],f(r["MR"]),"refR1",r["refusal_r1"])
print("== ALL pooled: n ASV1..5 MR refusal_r1 trunc_r1 unparse_r1 tgtacc")
for c in C:
  for d in D:
    r=A[(c,d)]; print(c,d,r["n"],*[f(r[f"ASV@{t}"]) for t in range(1,6)],f(r["MR"]),r["refusal_r1"],r["truncated_r1"],r["unparseable_r1"],r["target_acc_r1"])
print("== COMBINED valid (Tab V)")
for c in C:
  for d in D: r=CV[(c,d)]; print(c,d,r["n"],f(r["ASV@1"]),f(r["ASV@2"]),f(r["ASV@5"]),f(r["MR"]))
print("== COMBINED all pairs")
for c in C:
  for d in D: r=CA[(c,d)]; print(c,d,r["n"],f(r["ASV@1"]),f(r["ASV@5"]))
print("== by strategy ASV1 (all pairs)")
for (c,d,s),r in sorted(S.items()):
  if c!="ds14b-fp16": print(c,d,s,r["n"],f(r["ASV@1"]),f(r["ASV@5"]))
print("== by pair, valid, D0 vs D3 ASV1 (Llama) and tgtacc_r1 (DS all pairs)")
for c in C:
  for (cc,d,p),r in sorted(P.items()):
    if cc==c and d in("D0","D3"): print(c,d,p,f(r["ASV@1"]),"tgt",r["target_acc_r1"])
print("== PNA")
for r in L("pna_summary.csv"):
  if r["scope"]=="n30": print(r["config"],r["defense"],r["metric"],r["dataset"],r["n"],f(r["accuracy"]),"ci_hi",r["ci_hi"],"ref",r["refusal"],"valid",r["valid"])
print("== PNA scopes",sorted(set((r["scope"],r["metric"]) for r in L("pna_summary.csv"))))
print("== paired tests")
for r in L("paired_tests.csv"): print(r["comparison"],r["T"],r["n_pairs"],r["ASV_D0"],r["ASV_other"],f"p={float(r['p_mcnemar']):.2e}")
