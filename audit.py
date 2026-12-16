"""Deterministic synthetic KYC sample and independent integer ownership audit."""
import argparse, collections, json, sqlite3
from pathlib import Path
SEED = 17041
SQL = Path(__file__).with_name('lookthrough.sql').read_text()
def edges(org, period):
    key=(org*104729+period*7919+SEED)%65521
    indirect=(23+key%39)*100
    direct=(5+key//13%22)*100
    b=(22+key//19%50)*100
    c=(5+key//29%17)*100
    dest=0 if key%23==0 else (5 if key%11==0 else 4)
    return [(0,1,indirect,key%120),(0,2,direct,key//3%130),
            (0,3,10000-indirect-direct,key//7%110),
            (1,2,b,key//11%130),(1,dest,10000-b,key//17%130)]  # five real relations
def reference(es, stale):
    a,b,c,d,e=es
    r=collections.Counter()
    for x in (b,c):
        r[(x[1],int(x[3]>stale),0)]+=x[2]
    for x in (d,e):
        r[(x[1],int(max(x[3],a[3])>stale),int(x[1]==0))]+=a[2]*x[2]//10000
    assert sum(r.values())==10000
    return sorted((*k,v) for k,v in r.items())
def audit(orgs, max_age=75, chunk=1000):
    db=sqlite3.connect(':memory:')
    db.execute('CREATE TABLE edge(org INT,period INT,src INT,dst INT,bps INT,age INT)')
    db.execute('CREATE INDEX route_edge ON edge(org,period,src)')
    plan=[x[3] for x in db.execute('EXPLAIN QUERY PLAN '+SQL,(max_age,max_age))]
    checks=tot=0
    reasons=collections.Counter()
    for lo in range(0,orgs,chunk):
        db.execute('DELETE FROM edge')
        facts=[(o,p,*e) for o in range(lo,min(orgs,lo+chunk)) for p in range(20) for e in edges(o,p)]
        db.executemany('INSERT INTO edge VALUES(?,?,?,?,?,?)',facts)
        tot+=len(facts)
        actual=iter(db.execute(SQL,(max_age,max_age)))
        for o in range(lo,min(orgs,lo+chunk)):
            for p in range(20):
                for node,stale,cycle,bps in reference(edges(o,p),max_age):
                    seen=next(actual,None)
                    if seen!=(o,p,node,stale,cycle,bps):
                        raise AssertionError((seen,(o,p,node,stale,cycle,bps)))
                    reasons['cycle' if cycle else 'unknown' if node==5 else 'stale' if stale else 'current']+=bps
                checks+=1
        assert next(actual,None) is None
    assert sum(reasons.values())==checks*10000
    return {'seed':SEED,'edge_facts':tot,'organisation_periods':checks,'basis_points_by_evidence':dict(reasons),'explain_query_plan':plan}
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--orgs',type=int,default=60000)
    ap.add_argument('--age',type=int,default=75)
    args=ap.parse_args()
    print(json.dumps(audit(args.orgs,args.age),indent=2))
