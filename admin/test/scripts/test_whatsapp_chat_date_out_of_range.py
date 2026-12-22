""" A WhatsApp chat whose stored last message date is out of range must not get a made-up date. """
import pathlib
import sqlite3
import sys
import tempfile
import unittest
from datetime import datetime, timezone

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))

from scripts.artifacts import whatsappContacts  # pylint: disable=wrong-import-position


class _Context:
    def __init__(self, path):
        self.path = path

    def get_files_found(self):
        """ The one staged store. """
        return [self.path]

    def get_relative_path(self, path):
        """ The file name stands in for the path inside the extraction. """
        return pathlib.Path(path).name


class ChatDateOutOfRange(unittest.TestCase):
    """ whatsappChatSessions on a store with an ordinary, a missing and an out of range date. """

    def test_out_of_range_value_is_reported_as_stored(self):
        """ The date is blank and the stored value is kept, on that row only. """
        with tempfile.TemporaryDirectory() as folder:
            store = str(pathlib.Path(folder) / 'ChatStorage.sqlite')
            db = sqlite3.connect(store)
            db.execute('CREATE TABLE ZWACHATSESSION (ZLASTMESSAGEDATE, ZPARTNERNAME, ZCONTACTJID, '
                       'ZLASTMESSAGETEXT, ZUNREADCOUNT, ZARCHIVED, ZHIDDEN, ZREMOVED, '
                       'ZMESSAGECOUNTER)')
            for value in (700000000, 190000000000, None):
                db.execute('INSERT INTO ZWACHATSESSION (ZLASTMESSAGEDATE) VALUES (?)', (value,))
            db.commit()
            db.close()
            process = getattr(whatsappContacts.whatsappChatSessions, '__wrapped__')
            headers, rows, _source = process(_Context(store))
        names = [header[0] if isinstance(header, tuple) else header for header in headers]
        date, raw = names.index('Last Message Date'), names.index('Out of Range Date Value')
        self.assertEqual([len(row) for row in rows], [len(headers)] * 3)
        self.assertEqual([(row[date], row[raw]) for row in rows],
                         [(datetime(2023, 3, 8, 20, 26, 40, tzinfo=timezone.utc), ''),
                          ('', 190000000000), ('', '')])


if __name__ == '__main__':
    unittest.main()
