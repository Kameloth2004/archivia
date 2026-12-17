"""In-memory restoration history; no Qt, filesystem or model dependencies."""


class RestorationSession:
    def __init__(self, original, *, max_steps=8):
        if type(max_steps) is not int or max_steps < 1:
            raise ValueError("Invalid history limit")
        self.original = original.copy()
        self.original.setflags(write=False)
        self.max_steps = max_steps
        self._states = [(self.original, "Original", {})]
        self._index = 0
        self.pending = None

    @property
    def current(self):
        return self._states[self._index][0]

    @property
    def previous(self):
        return self._states[self._index - 1][0] if self.can_undo else None

    @property
    def can_undo(self):
        return self._index > 0

    @property
    def can_redo(self):
        return self._index + 1 < len(self._states)

    @property
    def history(self):
        return [(name, dict(params)) for _, name, params in self._states[:self._index+1]]

    def stage(self, result, name, params):
        if result.shape != self.original.shape or result.dtype != self.original.dtype:
            raise ValueError("Incompatible preview")
        result = result.copy()
        result.setflags(write=False)
        self.pending = (result, name, dict(params))

    def discard(self):
        self.pending = None

    def apply(self):
        if self.pending is None:
            return False
        self._states = self._states[:self._index+1] + [self.pending]
        self.pending = None
        if len(self._states) > self.max_steps + 1:
            self._states.pop(0)
        self._index = len(self._states)-1
        return True

    def undo(self):
        self.discard()
        if self.can_undo:
            self._index -= 1

    def redo(self):
        self.discard()
        if self.can_redo:
            self._index += 1

    def reset(self):
        self.discard()
        self._states = [(self.original, "Original", {})]
        self._index = 0
