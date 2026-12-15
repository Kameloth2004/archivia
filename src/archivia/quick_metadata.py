"""Explicit asynchronous metadata reads, using the existing V2 reader."""
from PySide6.QtCore import QRunnable

from .metadata import read_file_metadata
from .metadata.reader import format_metadata_report
from .quick_thumbnails import valid_item


class MetadataTask(QRunnable):
    def __init__(self, token, item, events):
        super().__init__()
        self.token, self.item, self.events = token, item, events

    def run(self):
        try:
            if not valid_item(self.item):
                raise ValueError("Arquivo alterado ou fora da origem. Atualize a pasta.")
            report = format_metadata_report(read_file_metadata(self.item[1]))
            if not valid_item(self.item):
                raise ValueError("Arquivo alterado durante a leitura.")
        except Exception as exc:
            report = "Não foi possível consultar os metadados: " + str(exc)
        self.events.metadataFinished.emit(self.token, report)
