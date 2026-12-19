import unittest
import memeswap


class Testmemeswap(unittest.TestCase):

    def test_import_example(self):
        model = memeswap.memeswap()
        out = model.import_example()
        assert 'image' in out
        assert 'video' in out
