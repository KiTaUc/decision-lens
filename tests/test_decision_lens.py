import sys,unittest
sys.path.insert(0,'src')
from decision_lens import score,constraints
class T(unittest.TestCase):
 def test_weighted_choice_and_constraint(self):
  opts=[{'name':'A','ratings':{'цена':5,'срок':1},'tags':['долго']},{'name':'B','ratings':{'цена':3,'срок':5}}];self.assertEqual(score(opts,[{'name':'цена','weight':1},{'name':'срок','weight':2}])[0]['name'],'B');self.assertEqual(constraints(opts,{'долго'}),['A'])
if __name__=='__main__':unittest.main()
