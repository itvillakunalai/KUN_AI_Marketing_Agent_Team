#!/usr/bin/env python3
import json, sys
R={"task_id","run_id","project_id","campaign_id","stage","objective","status","risk_level","input_refs","deliverables","approvals_required","handoff_to","next_action","created_at"}
S={"READY","NEEDS_APPROVAL","NEEDS_REVISION","BLOCKED_MISSING_DATA","BLOCKED_RISK","COMPLETED","FAILED_RETRYABLE","FAILED_FINAL"}
def main():
 d=json.load(open(sys.argv[1],encoding="utf-8")); e=[]
 if R-d.keys(): e.append("missing: "+", ".join(sorted(R-d.keys())))
 if d.get("status") not in S: e.append("invalid status")
 if d.get("risk_level") not in {"GREEN","AMBER","RED"}: e.append("invalid risk")
 print(json.dumps({"valid":not e,"errors":e},ensure_ascii=False)); return bool(e)
if __name__=="__main__": raise SystemExit(main())
