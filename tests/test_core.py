import unittest
from fisa_dosar.core import run

class Tests(unittest.TestCase):
    def test_missing_names_the_operator(self):
        config = {"operators": {"deer": "DEER"}, "items": [{"id": "req", "who": "Tu", "label": "Cerere către {operator}"}]}
        result = run({"operator": "deer", "present": []}, config)
        self.assertEqual(result["missing"][0]["label"], "Cerere către DEER")
        self.assertEqual(result["have"], 0)

if __name__ == '__main__':
    unittest.main()
