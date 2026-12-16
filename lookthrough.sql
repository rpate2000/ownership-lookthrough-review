WITH RECURSIVE routes(org,period,node,weight,stale,path,cycle) AS (
 SELECT org,period,dst,bps,age>?,printf('/0/%d/',dst),0 FROM edge WHERE src=0
 UNION ALL
 SELECT r.org,r.period,e.dst,r.weight*e.bps/10000,r.stale OR e.age>?,
 r.path||e.dst||'/',instr(r.path,printf('/%d/',e.dst))>0
 FROM routes r JOIN edge e ON e.org=r.org AND e.period=r.period AND e.src=r.node
 WHERE r.node=1 AND NOT r.cycle
)
SELECT org,period,node,stale,cycle,SUM(weight) FROM routes
WHERE node<>1 GROUP BY org,period,node,stale,cycle ORDER BY 1,2,3,4,5;
