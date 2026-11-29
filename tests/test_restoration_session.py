"""TEST-ONLY: synthetic restoration session states."""
import unittest
try:
    import numpy as np
except ImportError:
    np = None
from archivia.restoration_session import RestorationSession


@unittest.skipIf(np is None, "Optional NumPy unavailable")
class SessionTests(unittest.TestCase):
    def setUp(self):
        self.source = np.zeros((8,8,3), dtype=np.uint8)
        self.session = RestorationSession(self.source)

    def stage(self, value):
        self.session.stage(np.full_like(self.source, value), "Filtro", {"value": value})

    def test_apply_and_discard(self):
        self.stage(10)
        self.assertEqual(int(self.session.current[0,0,0]), 0)
        self.assertTrue(self.session.apply())
        self.stage(20)
        self.session.discard()
        self.assertFalse(self.session.apply())
        self.assertEqual(int(self.session.current[0,0,0]), 10)

    def test_undo_redo_and_branch(self):
        self.stage(10)
        self.session.apply()
        self.stage(20)
        self.session.apply()
        self.session.undo()
        self.assertEqual(int(self.session.current[0,0,0]), 10)
        self.session.redo()
        self.assertEqual(int(self.session.current[0,0,0]), 20)
        self.session.undo()
        self.stage(30)
        self.session.apply()
        self.assertFalse(self.session.can_redo)

    def test_original_and_reset(self):
        self.stage(10)
        self.session.apply()
        self.session.reset()
        np.testing.assert_array_equal(self.session.current, self.source)
        self.assertFalse(self.session.can_undo)
        self.assertFalse(self.session.can_redo)
        self.assertFalse(self.session.original.flags.writeable)

    def test_bounded_history(self):
        session = RestorationSession(self.source, max_steps=2)
        for value in (10,20,30,40):
            session.stage(np.full_like(self.source,value), "Filtro", {})
            session.apply()
        self.assertEqual(len(session.history),3)
        session.undo()
        session.undo()
        self.assertFalse(session.can_undo)
        session.reset()
        np.testing.assert_array_equal(session.current,self.source)

    def test_preview_copy_and_validation(self):
        preview = np.ones_like(self.source)
        self.session.stage(preview,"Filtro",{})
        preview[:] = 20
        self.session.apply()
        self.assertEqual(int(self.session.current[0,0,0]),1)
        with self.assertRaises(ValueError):
            self.session.stage(preview[:2],"Filtro",{})
