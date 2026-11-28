import unittest
from unittest.mock import patch
from dnsresolver import main
import socket

class TestCLI(unittest.TestCase):

    def test_successful_connection(self):
        with patch("dnsresolver.resolve_hostname", return_value= "192.0.2.10") as mock_dns:
            with patch("dnsresolver.tcp_connection", return_value= True) as mock_tcp:
                result = main(["google.com"])
                mock_dns.assert_called_once_with("google.com")
                mock_tcp.assert_called_once_with("192.0.2.10", 443)
                self.assertEqual(result, 0)
    
    def test_non_numeric_port(self):
        with self.assertRaises(SystemExit) as context:
            main(["google.com", "-p", "hello"])
        self.assertEqual(context.exception.code, 2)

    def test_missing_hostname(self):
        with self.assertRaises(SystemExit) as context:
            main([])
        self.assertEqual(context.exception.code, 2)

    def test_empty_hostname(self):
        with self.assertRaises(SystemExit) as context:
            main([" "])
        self.assertEqual(context.exception.code, 2)

    def test_invalid_port(self):
        with self.assertRaises(SystemExit) as context:
            main(["google.com", "-p", "999999"])
        self.assertEqual(context.exception.code, 2)
    
    def test_failure_dns(self):
        with patch("dnsresolver.resolve_hostname", 
                   side_effect=socket.gaierror("DNS resolution failed")) as mockdns:
            with patch("dnsresolver.tcp_connection") as mocktcp:
                result=main(["google.com"])
                mocktcp.assert_not_called()
                mockdns.assert_called_once_with("google.com")     
            self.assertEqual(result, 1)

    def test_tcp_failed(self):
        with patch("dnsresolver.resolve_hostname",
            return_value="192.0.2.10") as mockdns:
            with patch("dnsresolver.tcp_connection",
            side_effect=ConnectionRefusedError) as mocktcp:
                result = main(["google.com", "-p", "443"])
                mocktcp.assert_called_once_with("192.0.2.10", 443)
                mockdns.assert_called_once_with("google.com")
                
            self.assertEqual(result, 1)
    
    def test_tcp_timout(self):
        with patch("dnsresolver.resolve_hostname",
            return_value="192.0.2.10") as mockdns:
            with patch("dnsresolver.tcp_connection",
            side_effect=TimeoutError) as mocktcp:
                result = main(["google.com", "-p", "443"])
                mocktcp.assert_called_once_with("192.0.2.10", 443)
                mockdns.assert_called_once_with("google.com")
                
            self.assertEqual(result, 1)

    def test_net_error(self):
        with patch("dnsresolver.resolve_hostname",
            return_value="192.0.2.10") as mockdns:
            with patch("dnsresolver.tcp_connection",
            side_effect=OSError("Network unreachable")) as mocktcp:
                result = main(["google.com", "-p", "443"])
                mocktcp.assert_called_once_with("192.0.2.10", 443)
                mockdns.assert_called_once_with("google.com")
                
            self.assertEqual(result, 1)
    

    
                
                



                

                