"""Synthetic project round-trip and archive validation tests."""
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
import zipfile
import json
try:
    import numpy as np
except ImportError:
    np = None
from archivia.restoration_project import save_project, load_project, project_digest, KEYS
from archivia.restoration_session import RestorationSession
from archivia.restoration_mask_history import MaskHistory


@unittest.skipIf(np is None, "Optional NumPy unavailable")
class ProjectTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / "test.archivia"
        self.session = RestorationSession(np.zeros((20,30,4),dtype=np.uint8))
        self.masks = dict.fromkeys(KEYS)
        self.histories = {key: MaskHistory() for key in KEYS}
        self.settings = {"filter":"Cores","fields":{"temperature":0.5}}

    def save(self):
        return save_project(self.path,self.session,self.masks,self.histories,self.settings)

    def test_roundtrip_pending_and_redo(self):
        for value in (20,40):
            self.session.stage(np.full_like(self.session.original,value),"Cores",{"v":value})
            self.session.apply()
        self.session.undo()
        self.session.stage(np.full_like(self.session.original,30),"Cores",{})
        self.save()
        session,masks,histories,settings = load_project(self.path)
        self.assertTrue(session.can_redo)
        np.testing.assert_array_equal(session.pending[0],self.session.pending[0])
        np.testing.assert_array_equal(session.current,self.session.current)
        self.assertEqual(project_digest(session,masks,histories,settings),
                         project_digest(self.session,self.masks,self.histories,self.settings))

    def test_mask_history_roundtrip(self):
        for i,key in enumerate(KEYS):
            mask = np.zeros((20,30),dtype=bool)
            mask[i+1,2:8] = True
            self.histories[key].begin(None)
            self.histories[key].finish(mask)
            self.masks[key] = mask
        self.save()
        _,masks,histories,_ = load_project(self.path)
        for key in KEYS:
            np.testing.assert_array_equal(masks[key],self.masks[key])
            self.assertIsNone(histories[key].undo(masks[key]))
            np.testing.assert_array_equal(histories[key].redo(None),self.masks[key])

    def test_no_overwrite(self):
        self.save()
        original = self.path.read_bytes()
        with self.assertRaises(FileExistsError):
            self.save()
        self.assertEqual(self.path.read_bytes(),original)

    def test_invalid_version(self):
        with zipfile.ZipFile(self.path,"w") as z:
            z.writestr("manifest.json",json.dumps({"version":999}))
        with self.assertRaises(ValueError):
            load_project(self.path)

    def test_hash_mismatch(self):
        self.save()
        with zipfile.ZipFile(self.path) as z:
            entries = {name:z.read(name) for name in z.namelist()}
        manifest = json.loads(entries["manifest.json"])
        key = manifest["original"]
        entries[key] = bytes([1])+entries[key][1:]
        with zipfile.ZipFile(self.path,"w") as z:
            for name,data in entries.items():
                z.writestr(name,data)
        with self.assertRaises(ValueError):
            load_project(self.path)

    def test_oversize_shape(self):
        with zipfile.ZipFile(self.path,"w") as z:
            z.writestr("manifest.json",json.dumps({"version":1,"shape":[100000,100000,3]}))
        with self.assertRaises(ValueError):
            load_project(self.path)
