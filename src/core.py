import csv
def run(root):
 available=180;uses=[('garden',80,1),('cleaning',45,2),('flushing',70,3)];rows=[]
 for name,need,priority in sorted(uses,key=lambda x:-x[2]):sent=min(available,need);available-=sent;rows.append({'use':name,'requested_litres':need,'allocated_litres':sent,'status':'ALLOCATED' if sent==need else 'PARTIAL'})
 p=root/'artifacts/reuse_plan.csv';p.parent.mkdir(exist_ok=True)
 with p.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
 return p
