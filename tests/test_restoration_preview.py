"""Tests for preview request revisions and noncumulative adjustment."""
import unittest
from archivia.restoration_preview import PreviewRequests
from archivia.restoration_session import RestorationSession


class PreviewTests(unittest.TestCase):
    def test_latest_request_wins(self):
        requests = PreviewRequests()
        requests.request()
        first = requests.take()
        requests.invalidate()
        requests.request()
        self.assertFalse(requests.accepts(first))
        self.assertTrue(requests.queued)
        second = requests.take()
        self.assertTrue(requests.accepts(second))
        self.assertFalse(requests.queued)

    def test_cancel_invalidates_running_and_queued(self):
        requests = PreviewRequests()
        requests.request()
        revision = requests.take()
        requests.request()
        requests.invalidate()
        self.assertFalse(requests.accepts(revision))
        self.assertFalse(requests.queued)

    def test_preview_does_not_accumulate(self):
        try:
            import numpy as np
        except ImportError:
            self.skipTest("Optional NumPy unavailable")
        source = np.full((3,3,3),100,dtype=np.uint8)
        session = RestorationSession(source)
        session.stage(session.current+10,"test",{"amount":10})
        session.stage(session.current+20,"test",{"amount":20})
        self.assertFalse(session.can_undo)
        self.assertEqual(int(session.current[0,0,0]),100)
        self.assertEqual(int(session.pending[0][0,0,0]),120)
        session.apply()
        self.assertEqual(int(session.current[0,0,0]),120)
        self.assertEqual(len(session.history),2)
        session.undo()
        self.assertEqual(int(session.current[0,0,0]),100)
