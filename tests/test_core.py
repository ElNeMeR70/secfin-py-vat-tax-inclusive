import unittest, core
class T(unittest.TestCase):
    def test_ok(self):
        self.assertEqual(core.extract_vat(11400, 14.0)['net_cents'], 10000)
if __name__=='__main__': unittest.main()
