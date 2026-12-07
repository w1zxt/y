import hashlib,hmac,time
from collections import deque
from threading import Lock

def valid_signature(secret,body,signature):
    expected='sha256='+hmac.new(secret.encode(),body,hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected.encode(),signature.encode())

class Capture:
    def __init__(self):
        self.events=deque(maxlen=100)
        self.lock=Lock()
    def add(self,body,kind):
        with self.lock:
            self.events.appendleft({'at':time.time(),'content_type':kind,'body':body.decode('utf-8','replace')})
    def list(self):
        with self.lock:
            return list(self.events)
