import unittest,hmac,hashlib
from hookdeck.capture import Capture,valid_signature

class CaptureTests(unittest.TestCase):
    def test_signature(self):
        sig='sha256='+hmac.new(b'key',b'body',hashlib.sha256).hexdigest()
        self.assertTrue(valid_signature('key',b'body',sig))
        self.assertFalse(valid_signature('key',b'changed',sig))
    def test_limit(self):
        c=Capture()
        for i in range(101): c.add(str(i).encode(),'text/plain')
        self.assertEqual(len(c.list()),100)
        self.assertEqual(c.list()[0]['body'],'100')
