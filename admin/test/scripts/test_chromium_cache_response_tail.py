"""Pin the server, certificate and flag columns of scripts/artifacts/chromiumCacheRecords.py.

The pickles are built field by field in the order HttpResponseInfo::MakePickleImpl writes them
(net/http/http_response_info.cc lines 451-541 at chromium b58e1c55fc891d91f5ea7566a26c6cb4064a2e1b).
Expected values are written out, never read back from the code.
"""
import os
import pathlib
import struct
import sys
import tempfile
import unittest
from collections import Counter
from datetime import datetime, timedelta, timezone
from types import SimpleNamespace
from unittest import mock

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

from scripts.artifacts import chromiumCacheRecords as module  # pylint: disable=wrong-import-position
from scripts.chromium import blockfile_cache  # noqa: E402  pylint: disable=wrong-import-position
import test_discord_blockfile_cache as fixture  # pylint: disable=wrong-import-position

EPOCH_1601 = datetime(1601, 1, 1, tzinfo=timezone.utc)
REQUESTED = datetime(2026, 11, 3, 12, 0, 0, tzinfo=timezone.utc)
RECEIVED = REQUESTED + timedelta(seconds=1)
ORIGINAL = REQUESTED - timedelta(days=1)
VALID_FROM = datetime(2026, 1, 1, tzinfo=timezone.utc)
VALID_TO = datetime(2027, 1, 1, tzinfo=timezone.utc)


def _base_time(moment):
    return (moment - EPOCH_1601) // timedelta(microseconds=1)


def _pad(data):
    return data + bytes(-len(data) % 4)


def _string(data):
    return struct.pack('<i', len(data)) + _pad(data)


def _certificate(common_name, issuer_name):
    """A self-signed DER certificate made for the test, or None without the cryptography package."""
    if module.x509 is None:
        return None
    # pylint: disable=import-outside-toplevel
    from cryptography import x509
    from cryptography.hazmat.primitives import hashes
    from cryptography.hazmat.primitives.asymmetric import ec
    from cryptography.hazmat.primitives.serialization import Encoding
    from cryptography.x509.oid import NameOID
    key = ec.generate_private_key(ec.SECP256R1())
    cert = (x509.CertificateBuilder()
            .subject_name(x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, common_name)]))
            .issuer_name(x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, issuer_name)]))
            .public_key(key.public_key())
            .serial_number(1)
            .not_valid_before(VALID_FROM)
            .not_valid_after(VALID_TO)
            .sign(key, hashes.SHA256()))
    return cert.public_bytes(Encoding.DER)


def _response_info(flags, extra_flags=None, original=None, chain=(), cert_status=True,
                   connection_status=None, vary=b'', host=b'192.0.2.10', port=443, after=b''):
    """A version 3 HttpResponseInfo pickle with the given flags and fields."""
    flags |= 3
    body = b''
    if chain:
        flags |= 1 << 8
    if cert_status and chain:
        flags |= 1 << 10
    if connection_status is not None:
        flags |= 1 << 16
    if vary:
        flags |= 1 << 11
    if extra_flags is not None:
        flags |= 1 << 31
    body += struct.pack('<I', flags & 0xFFFFFFFF)
    if extra_flags is not None:
        body += struct.pack('<I', extra_flags)
    body += struct.pack('<qq', _base_time(REQUESTED), _base_time(RECEIVED))
    if original is not None:
        body += struct.pack('<q', _base_time(original))
    body += _string(b'HTTP/1.1 200 OK\x00content-type: image/png\x00\x00')
    if chain:
        body += struct.pack('<i', len(chain)) + b''.join(_string(der) for der in chain)
    if cert_status and chain:
        body += struct.pack('<I', 0)
    if connection_status is not None:
        body += struct.pack('<i', connection_status)
    body += vary
    body += _string(host) + _pad(struct.pack('<H', port)) + after
    return struct.pack('<I', len(body)) + body


def _columns(stream0):
    skips, layouts, failures = Counter(), Counter(), Counter()
    parsed = module.parse_response_info(stream0)
    columns = module._response_columns(parsed, stream0, skips, layouts, failures)  # pylint: disable=protected-access
    return columns, skips, layouts, failures


class ResponseTailTest(unittest.TestCase):
    def test_server_address_and_leaf_certificate_after_new_style_vary_data(self):
        leaf = _certificate('leaf.example', 'issuer.example')
        if leaf is None:
            self.skipTest('the cryptography package is not installed')
        middle = _certificate('issuer.example', 'root.example')
        vary = struct.pack('<i', 1) + b'\x11' * 32
        stream0 = _response_info(1 << 12 | 1 << 17, extra_flags=1 << 2, original=ORIGINAL, chain=(leaf, middle),
                                 connection_status=0x30000, vary=vary, after=_string(b'h2'))
        columns, skips, layouts, failures = _columns(stream0)
        self.assertEqual(columns, (EPOCH_1601 + timedelta(microseconds=_base_time(ORIGINAL)), 'Yes', 'No', 'No',
                                   '192.0.2.10', 443, 'CN=leaf.example', 'CN=issuer.example', VALID_FROM, VALID_TO, ''))
        self.assertEqual((skips, failures), (Counter(), Counter()))
        self.assertEqual(layouts, Counter({'SHA-256 with hash type': 1}))

    def test_md5_vary_data_with_its_hash_type(self):
        stream0 = _response_info(0, vary=struct.pack('<i', 0) + b'\x22' * 16, host=b'198.51.100.7', port=8080)
        columns, _skips, layouts, _failures = _columns(stream0)
        self.assertEqual(columns[4:6], ('198.51.100.7', 8080))
        self.assertEqual(layouts, Counter({'MD5 with hash type': 1}))

    def test_a_bare_16_byte_digest_is_read_as_the_older_layout(self):
        stream0 = _response_info(1 << 15 | 1 << 21, vary=b'\x7f' * 16, host=b'2001:db8::1', port=80)
        columns, skips, layouts, _failures = _columns(stream0)
        self.assertEqual(columns, ('', 'No', 'Yes', 'Yes', '2001:db8::1', 80, '', '', '', '', ''))
        self.assertEqual(skips, Counter())
        self.assertEqual(layouts, Counter({'16-byte digest without hash type': 1}))

    def test_a_bare_digest_whose_first_four_bytes_read_as_a_hash_type_keeps_its_address(self):
        for prefix in (b'\x00\x00\x00\x00', b'\x01\x00\x00\x00'):
            stream0 = _response_info(0, vary=prefix + b'\x7f' * 12, host=b'198.51.100.20', port=443)
            columns, skips, layouts, _failures = _columns(stream0)
            self.assertEqual(columns[4:6], ('198.51.100.20', 443))
            self.assertEqual(skips, Counter())
            self.assertEqual(layouts, Counter({'16-byte digest without hash type': 1}))

    def test_a_typed_digest_followed_by_more_fields_keeps_the_newer_layout(self):
        stream0 = _response_info(1 << 17, vary=struct.pack('<i', 0) + b'\x00' * 16, host=b'192.0.2.30',
                                 port=8443, after=_string(b'http/1.1'))
        columns, _skips, layouts, _failures = _columns(stream0)
        self.assertEqual(columns[4:6], ('192.0.2.30', 8443))
        self.assertEqual(layouts, Counter({'MD5 with hash type': 1}))

    def test_a_cut_typed_digest_does_not_become_an_empty_host_with_a_port(self):
        # A typed MD5 digest ending in four zero bytes, with the pickle cut after the host
        # length: the older layout would read an empty host and the host length as a port.
        whole = _response_info(0, vary=struct.pack('<i', 0) + b'\x5a' * 12 + b'\x00' * 4, host=b'192.0.2.40')
        cut = len(whole) - len(_string(b'192.0.2.40')) - 4 + 4
        stream0 = struct.pack('<I', cut - 4) + whole[4:cut]
        columns, skips, _layouts, _failures = _columns(stream0)
        self.assertEqual(columns[4:6], ('', ''))
        self.assertEqual(sum(skips.values()), 1)

    def test_signed_certificate_timestamps_blank_only_the_fields_after_the_headers(self):
        stream0 = _response_info(1 << 20 | 1 << 12, host=b'192.0.2.99')
        columns, skips, _layouts, _failures = _columns(stream0)
        self.assertEqual(columns, ('', 'Yes', 'No', 'No', '', '', '', '', '', '', ''))
        self.assertEqual(skips, Counter({'signed certificate timestamps stored (not read)': 1}))

    def test_signed_certificate_timestamps_keep_a_fully_read_leaf_certificate(self):
        leaf = _certificate('leaf.example', 'issuer.example')
        if leaf is None:
            self.skipTest('the cryptography package is not installed')
        stream0 = _response_info(1 << 20, chain=(leaf,), host=b'192.0.2.99')
        columns, skips, _layouts, _failures = _columns(stream0)
        self.assertEqual(columns, ('', 'No', 'No', 'No', '', '',
                                   'CN=leaf.example', 'CN=issuer.example', VALID_FROM, VALID_TO, ''))
        self.assertEqual(skips, Counter({'signed certificate timestamps stored (not read)': 1}))

    def test_a_certificate_that_does_not_decode_keeps_the_address(self):
        stream0 = _response_info(0, chain=(b'\x30\x03\x02\x01\x00',))
        columns, skips, _layouts, failures = _columns(stream0)
        self.assertEqual(columns[4:], ('192.0.2.10', 443, '', '', '', '', ''))
        self.assertEqual(skips, Counter())
        self.assertEqual(sum(failures.values()), 1)

    def test_an_unset_endpoint_is_blank(self):
        columns, _skips, _layouts, _failures = _columns(_response_info(0, host=b'', port=0))
        self.assertEqual(columns[4:6], ('', ''))

    def test_a_chain_that_runs_past_the_payload_is_skipped(self):
        stream0 = bytearray(_response_info(0, host=b'192.0.2.10'))
        struct.pack_into('<I', stream0, 4, struct.unpack_from('<I', stream0, 4)[0] | 1 << 8)
        columns, skips, _layouts, _failures = _columns(bytes(stream0))
        self.assertEqual(columns[4:], ('',) * 7)
        self.assertEqual(sum(skips.values()), 1)

    def test_no_response_info_leaves_every_new_column_blank(self):
        self.assertEqual(_columns(b'')[0], ('',) * 11)


def _chain(servers, chain_id=-1):
    body = struct.pack('<ii', chain_id, len(servers))
    for scheme, host_port in servers:
        body += struct.pack('<i', scheme) + _string(host_port)
    return body


class ProxyChainTest(unittest.TestCase):
    def test_an_empty_stored_chain_reads_as_direct(self):
        stream0 = _response_info(0, extra_flags=1 << 1, after=_chain([]))
        self.assertEqual(_columns(stream0)[0][-1], 'Direct')

    def test_a_stored_proxy_is_named_with_its_scheme(self):
        stream0 = _response_info(0, extra_flags=1 << 1, after=_chain([(1 << 5, b'proxy.test:443'), (1 << 2, b'192.0.2.7:8080')]))
        columns = _columns(stream0)[0]
        self.assertEqual(columns[-1], 'HTTPS proxy.test:443; HTTP 192.0.2.7:8080')
        self.assertEqual(columns[4:6], ('192.0.2.10', 443))

    def test_a_negative_chain_count_is_blank(self):
        stream0 = _response_info(0, extra_flags=1 << 1, after=struct.pack('<ii', -1, -1))
        self.assertEqual(_columns(stream0)[0][-1], '')

    def test_no_stored_chain_is_blank(self):
        self.assertEqual(_columns(_response_info(0, extra_flags=0))[0][-1], '')

    def test_a_chain_that_does_not_end_at_the_payload_end_is_blank(self):
        stream0 = _response_info(0, extra_flags=1 << 1, after=_chain([]) + b'\0\0\0\0')
        self.assertEqual(_columns(stream0)[0][-1], '')


class RowShapeTest(unittest.TestCase):
    def test_every_row_is_as_wide_as_the_headers(self):
        profile = os.path.join('Users', 'kd', 'AppData', 'Local', 'Google', 'Chrome', 'User Data', 'Default',
                               'Cache', 'Cache_Data')
        with tempfile.TemporaryDirectory() as tmp:
            cache = fixture.BlockfileCache(os.path.join(tmp, profile))
            cache.add('https://kd.test/a.js', b'var a=1;', 'text/javascript', bucket=1)
            files = cache.write()
            context = SimpleNamespace(
                get_files_found=lambda: files,
                get_relative_path=lambda p: pathlib.Path(p).relative_to(tmp).as_posix())
            with mock.patch.object(module, 'logfunc'), mock.patch('scripts.chromium.browser_profiles.logfunc'):
                headers, rows, _source = module.chromiumCacheRecords.__wrapped__(context)
        self.assertEqual(len(rows), 1)
        self.assertEqual(len(rows[0]), len(headers))


class EvictedEntryTest(unittest.TestCase):
    def _cache(self, tmp):
        profile = os.path.join('Users', 'kd', 'AppData', 'Local', 'Google', 'Chrome', 'User Data', 'Default',
                               'Cache', 'Cache_Data')
        cache = fixture.BlockfileCache(os.path.join(tmp, profile))
        cache.add('https://kd.test/live.png', b'\x89PNG\r\n\x1a\n', 'image/png', bucket=1)
        # a stale body and response info left on an evicted record must not be read
        cache.add('https://kd.test/evicted.png', b'\x89PNG\r\n\x1a\nstale', 'image/png', bucket=2, state=1)
        cache.add('https://kd.test/doomed.png', b'', 'image/png', bucket=3, state=2)
        return cache.write()

    def test_the_reader_leaves_evicted_entries_out_unless_asked(self):
        with tempfile.TemporaryDirectory() as tmp:
            files = self._cache(tmp)
            default = [e.url for e in blockfile_cache.iter_entries(files)]
            asked = {e.url: e.state for e in blockfile_cache.iter_entries(files, include_evicted=True)}
        self.assertEqual(default, ['https://kd.test/live.png'])
        self.assertEqual(asked, {'https://kd.test/live.png': 0, 'https://kd.test/evicted.png': 1})

    def test_media_cache_records_read_normal_entries_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = os.path.join(tmp, 'Users', 'kd', 'AppData', 'Local', 'Google', 'Chrome', 'User Data',
                                  'Default', 'Media Cache')
            cache = fixture.BlockfileCache(folder)
            cache.add('https://kd.test/live.mp4', b'\x00\x00\x00\x18ftypmp42', 'video/mp4', bucket=1)
            cache.add('https://kd.test/evicted.mp4', b'', 'video/mp4', bucket=2, state=1)
            files = cache.write()
            context = SimpleNamespace(
                get_files_found=lambda: files,
                get_relative_path=lambda p: pathlib.Path(p).relative_to(tmp).as_posix())
            with mock.patch.object(module, 'logfunc'), mock.patch('scripts.chromium.browser_profiles.logfunc'), \
                    mock.patch.object(module, 'check_in_embedded_media', return_value=''):
                headers, rows, _source = module.chromiumMediaCacheRecords.__wrapped__(context)
        names = [h if isinstance(h, str) else h[0] for h in headers]
        self.assertNotIn('Entry State', names)
        self.assertEqual([r[names.index('URL')] for r in rows], ['https://kd.test/live.mp4'])
        self.assertTrue(all(len(r) == len(headers) for r in rows))

    def test_the_artifact_reports_an_evicted_entry_with_its_state(self):
        with tempfile.TemporaryDirectory() as tmp:
            files = self._cache(tmp)
            context = SimpleNamespace(
                get_files_found=lambda: files,
                get_relative_path=lambda p: pathlib.Path(p).relative_to(tmp).as_posix())
            with mock.patch.object(module, 'logfunc'), mock.patch('scripts.chromium.browser_profiles.logfunc'), \
                    mock.patch.object(module, 'check_in_embedded_media', return_value=''):
                headers, rows, _source = module.chromiumCacheRecords.__wrapped__(context)
        column = [h if isinstance(h, str) else h[0] for h in headers].index('Entry State')
        url = [h if isinstance(h, str) else h[0] for h in headers].index('URL')
        self.assertEqual(sorted((r[url], r[column]) for r in rows),
                         [('https://kd.test/evicted.png', 'Evicted'), ('https://kd.test/live.png', 'Normal')])
        names = [h if isinstance(h, str) else h[0] for h in headers]
        evicted = dict(zip(names, next(r for r in rows if r[column] == 'Evicted')))
        live = dict(zip(names, next(r for r in rows if r[column] == 'Normal')))
        self.assertEqual((live['Body File'], live['Body Size (bytes)']), ('data_2', 8))
        for name in ('Response Time', 'Request Time', 'HTTP Status', 'Content Type', 'Remote IP', 'Body File'):
            self.assertIn(evicted[name], ('', None), name)
        self.assertEqual(evicted['Body Size (bytes)'], 0)


if __name__ == '__main__':
    unittest.main()
