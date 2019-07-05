import unittest
import re
from ..helpers import grow

def run_tests(pattern='.*', verbosity=1):
    full_suite = unittest.TestLoader().discover('.')
    suite = _filter_tests(full_suite, pattern)
    runner = unittest.TextTestRunner(verbosity=verbosity)
    all_passed = runner.run(suite).wasSuccessful()
    if all_passed:
        print(grow("Testing passed!", 'green'))
    else:
        print(grow("Testing failed. See the output above.", 'red'))
    return all_passed


def _filter_tests(suite, pattern):
    regex = re.compile(pattern)
    new_suite = unittest.TestSuite()
    for test in _list_of_tests(suite):
        if regex.match(test.id()):
            new_suite.addTest(test)
    return new_suite

def _list_of_tests(suite):
    for test in suite:
        if unittest.suite._isnotsuite(test):
            yield test
        else:
            for t in _list_of_tests(test):
                yield t


if __name__ == '__main__':
    run_tests(verbosity=2)
