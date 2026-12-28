import unittest,sys,os
sys.path.insert(0,os.path.dirname(os.path.dirname(__file__)))
from scamshield import analyze
class T(unittest.TestCase):
    def test_scam(self): self.assertGreaterEqual(analyze('Account blocked! Send OTP now http://bit.ly/x')['score'],60)
    def test_bengali(self): self.assertGreaterEqual(analyze('অভিনন্দন! পুরস্কার পেতে ওটিপি পাঠান')['score'],50)
    def test_safe(self): self.assertLess(analyze('Meeting tomorrow at 10 am in the office')['score'],30)
if __name__=='__main__': unittest.main()
