import unittest
from streamlit.testing.v1 import AppTest
from engine import load, predict, transform, FILE


class Tests(unittest.TestCase):
    def setUp(self):
        self.b = load()
        self.row = {k:v[0] for k,v in (self.b["levels"] | self.b["limits"]).items()}

    def test_bounds(self):
        for k, values in (self.b["levels"] | self.b["limits"]).items():
            for value in values:
                label, p = predict(self.row | {k:value}, self.b)
                self.assertEqual(label, int(p>.5))
        for k, (lo,hi) in self.b["limits"].items():
            for n in [lo-1, hi+1]:
                with self.assertRaises(ValueError):
                    transform(self.row | {k:n}, self.b)

    def test_encoding(self):
        for n in [-1,0,871]:
            x = transform(self.row | {"job":"unknown","pdays":n,"loan":"yes"},self.b)
            self.assertEqual(x.shape,(1,42))
            self.assertEqual(x.at[0,"was_contacted_before"],int(n!=-1))
            self.assertTrue(x.at[0,"job_unknown"] and x.at[0,"loan"])
        self.assertEqual(self.b["scores"],[.887,.553,.197,.290])

    def test_ui(self):
        a = AppTest.from_file(str(FILE.with_name("app.py")), default_timeout=30).run()
        self.assertFalse(a.exception)
        self.assertEqual({w.key for w in [*a.number_input,*a.selectbox]},set(self.row))
        for i, expected in enumerate([(0,.2),(1,.8)]):
            a.button[i].click().run()
            a.button[2].click().run()
            self.assertFalse(a.exception)
            self.assertEqual(predict({k:a.session_state[k] for k in self.row},self.b),expected)
            self.assertIn("subscribe",(a.success or a.info)[0].value)
        a.button[3].click().run()
        self.assertEqual(a.session_state["age"],35)
        self.assertFalse(a.success or a.info)
