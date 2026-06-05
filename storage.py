import json, os, time, re
from threading import Lock

class SimpleStorage:
    def __init__(self, filename="bot_data.json"):
        self.filename = filename
        self._lock = Lock()
        self._data = {}
        self._load()

    def _load(self):
        if os.path.exists(self.filename):
            with open(self.filename, 'r', encoding='utf-8') as f:
                self._data = json.load(f)
        else:
            self._data = {}
        # تحويل القيم إلى صيغة موحدة مع expiry (إذا لزم)
        for k, v in list(self._data.items()):
            if isinstance(v, dict) and 'value' in v and 'expiry' in v:
                if v['expiry'] and v['expiry'] < time.time():
                    del self._data[k]
            else:
                self._data[k] = {'value': v, 'expiry': None}
        self._save()

    def _save(self):
        with self._lock:
            with open(self.filename, 'w', encoding='utf-8') as f:
                json.dump(self._data, f, ensure_ascii=False, indent=2)

    def get(self, key, default=None):
        v = self._data.get(key)
        if v and v.get('expiry') and v['expiry'] < time.time():
            self.delete(key)
            return default
        return v['value'] if v else default

    def set(self, key, value, ex=None):
        expiry = time.time() + ex if ex else None
        self._data[key] = {'value': value, 'expiry': expiry}
        self._save()

    def delete(self, key):
        if key in self._data:
            del self._data[key]
            self._save()

    # العمليات الأساسية للتوافق مع Redis
    def sadd(self, key, *members):
        s = self.get(key, set())
        if not isinstance(s, set):
            s = set(s) if s else set()
        added = 0
        for m in members:
            if m not in s:
                s.add(m)
                added += 1
        self.set(key, s)
        return added

    def srem(self, key, *members):
        s = self.get(key, set())
        if not isinstance(s, set):
            s = set(s) if s else set()
        removed = 0
        for m in members:
            if m in s:
                s.discard(m)
                removed += 1
        self.set(key, s)
        return removed

    def smembers(self, key):
        s = self.get(key, set())
        return s if isinstance(s, set) else set()

    def sismember(self, key, member):
        return member in self.smembers(key)

    def hset(self, name, key=None, value=None, mapping=None):
        if mapping is not None:
            for k, v in mapping.items():
                self.hset(name, k, v)
            return
        h = self.get(name, {})
        if not isinstance(h, dict):
            h = {}
        h[key] = value
        self.set(name, h)

    def hget(self, name, key):
        h = self.get(name, {})
        return h.get(key) if isinstance(h, dict) else None

    def hdel(self, name, *keys):
        h = self.get(name, {})
        if not isinstance(h, dict):
            return 0
        deleted = 0
        for k in keys:
            if k in h:
                del h[k]
                deleted += 1
        self.set(name, h)
        return deleted

    def hgetall(self, name):
        h = self.get(name, {})
        return h if isinstance(h, dict) else {}

    def keys(self, pattern=None):
        all_keys = list(self._data.keys())
        if pattern is None:
            return all_keys
        regex = pattern.replace('*', '.*')
        return [k for k in all_keys if re.match(regex, k)]

    def ttl(self, key):
        v = self._data.get(key)
        if not v:
            return -2
        if v.get('expiry') is None:
            return -1
        remaining = int(v['expiry'] - time.time())
        return remaining if remaining > 0 else -2

    def expire(self, key, seconds):
        v = self._data.get(key)
        if not v:
            return False
        v['expiry'] = time.time() + seconds
        self._save()
        return True

    def setex(self, key, ttl, value):
        self.set(key, value, ex=ttl)