import unittest

import validate


class CatalogTests(unittest.TestCase):
    def test_sum(self):
        for values, expected in [([], 0), ([4294967295, 1], 4294967296)]:
            validate.check_sum(dict(id='test', input=values, expected=expected))

        for values, expected in [([4294967295, 1], 0), ([2**32], 2**32), ([-1], -1),
                                 ([True], 1), ([1], 1.0)]:
            with self.subTest(values=values, expected=expected), self.assertRaises(ValueError):
                validate.check_sum(dict(id='test', input=values, expected=expected))

    def test_catalog_references(self):
        catalog = validate.load('catalog.json')
        language = catalog['languages'][0]
        claim = language['claims'][0]
        impl = catalog['kernels'][0]['implementations'][0]
        for row, key, value in [(language, 'id', 'café'), (claim, 'evidence', 'file:///local'),
                                (claim, 'support', 'yes'), (impl, 'language', 'missing'),
                                (impl, 'source', 'kernels/../outside.c')]:
            original = row[key]
            row[key] = value
            with self.subTest(key=key), self.assertRaises(ValueError):
                validate.check_catalog(catalog)
            row[key] = original

    def test_plan(self):
        index = validate.check_catalog(validate.load('catalog.json'))
        plan = validate.load('examples/plan.json')
        validate.check_plan(plan, index)
        for key, value in [('threads', True), ('version', 1.0), ('workload', 'unknown'),
                           ('language', 'python'), ('command', 'extra')]:
            with self.subTest(key=key), self.assertRaises(ValueError):
                validate.check_plan({**plan, key: value}, index)

        with self.assertRaises(ValueError):
            validate.unique_object([('goal', 'strict'), ('goal', 'optimized')])
