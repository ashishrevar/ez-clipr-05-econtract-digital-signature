import unittest
from tools.econtract_sig import sign_contract, verify_contract


class TestEContract(unittest.TestCase):
    def test_tamper_detection(self):
        doc = b"contract amount=100"
        sig = sign_contract(doc, b"secret")
        self.assertTrue(verify_contract(doc, b"secret", sig))
        self.assertFalse(verify_contract(b"contract amount=900", b"secret", sig))


if __name__ == "__main__":
    unittest.main()
