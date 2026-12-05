"""Bounded, independent mask histories; snapshots use one bit per pixel."""
class MaskHistory:
    def __init__(self, limit=12):
        self.limit = limit
        self._undo = []
        self._redo = []
        self._before = None
        self.active = False

    @staticmethod
    def _pack(mask):
        import numpy as np
        if mask is None or not mask.any():
            return None
        return mask.shape, np.packbits(mask, axis=None).tobytes()

    @staticmethod
    def _unpack(snapshot):
        import numpy as np
        if snapshot is None:
            return None
        shape, data = snapshot
        return np.unpackbits(np.frombuffer(data, dtype=np.uint8),
                             count=shape[0]*shape[1]).reshape(shape).astype(bool)

    @property
    def can_undo(self):
        return bool(self._undo)

    @property
    def can_redo(self):
        return bool(self._redo)

    def begin(self, mask):
        if not self.active:
            self._before = self._pack(mask)
            self.active = True

    def finish(self, mask):
        if not self.active:
            return
        before = self._before
        self.active = False
        self._before = None
        if before != self._pack(mask):
            self._undo.append(before)
            self._undo = self._undo[-self.limit:]
            self._redo.clear()

    def undo(self, mask):
        self.finish(mask)
        if not self.can_undo:
            return mask
        self._redo.append(self._pack(mask))
        return self._unpack(self._undo.pop())

    def redo(self, mask):
        self.finish(mask)
        if not self.can_redo:
            return mask
        self._undo.append(self._pack(mask))
        return self._unpack(self._redo.pop())

    def reset(self):
        self._undo.clear()
        self._redo.clear()
        self.active = False
        self._before = None
