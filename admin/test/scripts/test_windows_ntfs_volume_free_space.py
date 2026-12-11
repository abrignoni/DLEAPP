"""Pin the rows in scripts/artifacts/windowsNtfsVolumeFreeSpace.py.

The records are built from XML of the shape python-evtx renders for event 142 (made-up values); the expected
rows are written out.
"""
import datetime
import pathlib
import sys
import unittest
from xml.etree import ElementTree

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT))

from scripts.artifacts import windowsNtfsVolumeFreeSpace as free_space  # pylint: disable=wrong-import-position
from scripts.windows_evtx import EventRecord  # pylint: disable=wrong-import-position

NS = 'http://schemas.microsoft.com/win/2004/08/events/event'
LOG = '/case/data/vol1/Windows/System32/winevt/Logs/Microsoft-Windows-Ntfs%4Operational.evtx'
TIME = datetime.datetime(2023, 1, 6, 3, 36, 3, 548039, tzinfo=datetime.timezone.utc)
GUID = '{11111111-2222-3333-4444-555555555555}'
V1 = [('VolumeGuid', GUID), ('VolumeNameLength', '2'), ('VolumeName', 'D:'), ('IsBootVolume', 'False'),
      ('ElapsedSeconds', '3600'), ('AvailabeSpaceMinStr', '1.50 GB'), ('AvailabeSpaceMaxStr', '2.00 GB'),
      ('AvailabeSpaceDeltaStr', '0.50 GB'), ('AvailableClustersMin', '393216'), ('AvailableClustersMax', '524288'),
      ('UnallocatedClustersMin', '393216'), ('UnallocatedClustersMax', '524288'), ('VolumeSizeInBytes', '8589934592'),
      ('ClusterSize', '4096')]
V0 = [('VolumeGuid', GUID), ('VolumeNameLength', '2'), ('VolumeName', 'C:'), ('LowestFreeSpaceInBytes', '41000000512'),
      ('HighestFreeSpaceInBytes', '43000000512'), ('IsBootVolume', 'True')]


def record(record_id, fields, event_id='142'):
    data = ''.join(f'<Data Name="{name}">{value}</Data>' for name, value in fields)
    xml = (f'<Event xmlns="{NS}"><System><Provider Name="Microsoft-Windows-Ntfs"></Provider>'
           f'<EventID>{event_id}</EventID><TimeCreated SystemTime="2023-01-06 03:36:03.548039+00:00"></TimeCreated>'
           f'<EventRecordID>{record_id}</EventRecordID><Channel>Microsoft-Windows-Ntfs/Operational</Channel>'
           f'<Computer>LAB-PC</Computer></System><EventData>{data}</EventData></Event>')
    return EventRecord(ElementTree.fromstring(xml), LOG)


class _Context:
    @staticmethod
    def get_files_found():
        return [LOG]

    @staticmethod
    def get_relative_path(path):
        return path.split('/data/', 1)[1] if '/data/' in path else path


class RowTest(unittest.TestCase):
    def test_the_cluster_layout_fills_the_space_and_size_columns(self):
        self.assertEqual(free_space.free_space_row(record('9', V1)),
                         (TIME, 'D:', GUID, 'False', '3600', '1.50 GB', '2.00 GB', '0.50 GB', '393216', '524288',
                          '', '', '8589934592', '4096', '9', 'LAB-PC'))

    def test_the_older_layout_fills_the_byte_columns_only(self):
        self.assertEqual(free_space.free_space_row(record('3', V0)),
                         (TIME, 'C:', GUID, 'True', '', '', '', '', '', '', '41000000512', '43000000512', '', '',
                          '3', 'LAB-PC'))


if __name__ == '__main__':
    unittest.main()
