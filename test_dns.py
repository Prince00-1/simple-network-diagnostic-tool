import unittest
from unittest.mock import patch
from dnsresolver import resolve_hostname
import socket

class TestDNSResolver(unittest.TestCase):
    
    def test_valid_hostname(self):

        with patch("dnsresolver.socket.gethostbyname",  return_value="192.0.2.10"):
            result = resolve_hostname("google.com")
            self.assertEqual(result, "192.0.2.10")
    
    def test_invalid_hostname(self):

        with patch("dnsresolver.socket.gethostbyname",side_effect=socket.gaierror("Simulated DNS failure")):
            with self.assertRaises(socket.gaierror):
                resolve_hostname("fakeahh.xyz")

    