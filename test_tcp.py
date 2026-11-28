import unittest
from unittest.mock import patch
from dnsresolver import tcp_connection

class TestTCPConnection(unittest.TestCase):

    def test_successful_connection(self):
        with patch("dnsresolver.socket.create_connection") as mock_connect:
            result = tcp_connection("192.0.2.10", 443)
            self.assertTrue(result)
            mock_connect.assert_called_once_with(("192.0.2.10", 443),timeout=3)

    def test_connection_refused(self):
        with patch("dnsresolver.socket.create_connection", side_effect=ConnectionRefusedError("Connection refused")):
            with self.assertRaises(ConnectionRefusedError):
                tcp_connection("192.0.2.10", 443)

    def test_connection_timeout(self):
        with patch("dnsresolver.socket.create_connection", side_effect=TimeoutError("Connection Timed out")):
            with self.assertRaises(TimeoutError):
                tcp_connection("192.0.2.10", 443)