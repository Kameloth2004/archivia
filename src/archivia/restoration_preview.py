"""Track preview requests and reject results from superseded revisions."""


class PreviewRequests:
    def __init__(self):
        self.revision = 0
        self.queued = False

    def invalidate(self):
        self.revision += 1
        self.queued = False

    def request(self):
        self.queued = True

    def take(self):
        self.queued = False
        return self.revision

    def accepts(self, revision):
        return revision == self.revision
