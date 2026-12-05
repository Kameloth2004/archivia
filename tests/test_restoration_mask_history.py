"""TEST-ONLY: synthetic mask history."""
import unittest
try:
    import numpy as np
except ImportError:
    np = None
from archivia.restoration_mask_history import MaskHistory


@unittest.skipIf(np is None, "Optional NumPy unavailable")
class MaskHistoryTests(unittest.TestCase):
    def test_entire_stroke_single_operation(self):
        h = MaskHistory()
        mask = np.zeros((9,13), dtype=bool)
        h.begin(mask)
        mask[2,3:8] = True
        h.begin(mask)
        mask[3,3:8] = True
        h.finish(mask)
        original = mask.copy()
        self.assertIsNone(h.undo(mask))
        self.assertFalse(h.can_undo)
        np.testing.assert_array_equal(h.redo(None), original)

    def test_independent_categories(self):
        a,b,c = MaskHistory(),MaskHistory(),MaskHistory()
        mask = np.ones((3,5),dtype=bool)
        for h in (a,b,c):
            h.begin(None)
            h.finish(mask)
        a.undo(mask)
        self.assertFalse(a.can_undo)
        self.assertTrue(b.can_undo)
        self.assertTrue(c.can_undo)

    def test_noop_preserves_redo(self):
        h = MaskHistory()
        mask = np.ones((3,5),dtype=bool)
        h.begin(None)
        h.finish(mask)
        h.undo(mask)
        h.begin(None)
        h.finish(np.zeros_like(mask))
        self.assertTrue(h.can_redo)

    def test_new_edit_invalidates_redo(self):
        h = MaskHistory()
        mask = np.ones((3,5),dtype=bool)
        h.begin(None)
        h.finish(mask)
        h.undo(mask)
        h.begin(None)
        mask[0,0] = False
        h.finish(mask)
        self.assertFalse(h.can_redo)

    def test_clear_is_undoable_and_snapshot_immutable(self):
        h = MaskHistory()
        mask = np.ones((3,5),dtype=bool)
        h.begin(mask)
        h.finish(None)
        mask[:] = False
        restored = h.undo(None)
        self.assertTrue(restored.all())
        self.assertIsNone(h.redo(restored))

    def test_bound_and_reset(self):
        h = MaskHistory(limit=2)
        mask = np.zeros((3,5),dtype=bool)
        for i in range(4):
            h.begin(mask)
            mask[0,i] = True
            h.finish(mask)
        mask = h.undo(mask)
        mask = h.undo(mask)
        self.assertEqual(mask.sum(),2)
        self.assertFalse(h.can_undo)
        h.reset()
        self.assertFalse(h.can_redo)
        self.assertFalse(h.active)
