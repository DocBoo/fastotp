"""
Unit tests 
"""

from fastotp_db import isOTP_ServerAlive

class TestServer:

    def test_isAlive(self):
        assert True == isOTP_ServerAlive()