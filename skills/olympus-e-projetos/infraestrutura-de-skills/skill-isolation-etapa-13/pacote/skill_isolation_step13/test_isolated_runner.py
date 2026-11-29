import unittest
from isolated_runner import execute, Limits, IsolationError, ExecutionTimeout, ExecutionFailure

ALLOW = {'skill_unit_economics','skill_slow','skill_crash'}
class Tests(unittest.TestCase):
    def test_success(self):
        self.assertEqual(execute('skill_unit_economics',{'revenue':100,'variable_cost':30},allowed_modules=ALLOW)['contribution'],'70')
    def test_decimal(self):
        self.assertEqual(execute('skill_unit_economics',{'revenue':'0.3','variable_cost':'0.1'},allowed_modules=ALLOW)['contribution'],'0.2')
    def test_denied(self):
        with self.assertRaises(IsolationError): execute('os',{},allowed_modules=ALLOW)
    def test_bad_name(self):
        with self.assertRaises(IsolationError): execute('../skill_unit_economics',{},allowed_modules=ALLOW)
    def test_bad_input(self):
        with self.assertRaises(IsolationError): execute('skill_unit_economics',[],allowed_modules=ALLOW)
    def test_input_limit(self):
        with self.assertRaises(IsolationError): execute('skill_unit_economics',{'x':'x'*100},allowed_modules=ALLOW,limits=Limits(input_bytes=10))
    def test_bad_limits(self):
        with self.assertRaises(IsolationError): execute('skill_unit_economics',{},allowed_modules=ALLOW,limits=Limits(wall_seconds=0))
    def test_crash(self):
        with self.assertRaises(ExecutionFailure): execute('skill_crash',{},allowed_modules=ALLOW)
    def test_timeout(self):
        with self.assertRaises(ExecutionTimeout): execute('skill_slow',{},allowed_modules=ALLOW,limits=Limits(wall_seconds=.2))
    def test_missing_required(self):
        with self.assertRaises(ExecutionFailure): execute('skill_unit_economics',{},allowed_modules=ALLOW)
if __name__=='__main__': unittest.main()
