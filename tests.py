import unittest
from audit import audit, edges, reference
class Tests(unittest.TestCase):
    def test_every_evidence_disposition(self):
        r=audit(100,75,71)
        self.assertEqual(r['edge_facts'],10000)
        self.assertEqual(r['organisation_periods'],2000)
        self.assertEqual(set(r['basis_points_by_evidence']),{'cycle','unknown','stale','current'})
    def test_ancestors_age_and_conservation(self):
        edges_=[(0,1,5000,100),(0,2,1000,10),(0,3,4000,2),(1,2,5000,12),(1,0,5000,1)]
        self.assertEqual(reference(edges_,75),[(0,1,1,2500),(2,0,0,1000),(2,1,0,2500),(3,0,0,4000)])
    def test_strict_policy_age_is_monotone(self):
        for o in range(100):
            e=edges(o,3)
            cur=lambda age:sum(bps for n,s,c,bps in reference(e,age) if not s and not c and n!=5)
            self.assertLessEqual(cur(25),cur(90))
if __name__=='__main__':unittest.main()
