# Patch framework: original-line addressing on base_v3.tex (1-based line numbers).
import re, difflib
class Doc:
    def __init__(self, path):
        self.L = open(path, encoding='utf-8').read().split('\n')
        self.O = list(self.L)
        self.log = []
    def rng(self, a, b=None):
        b = a if b is None else b
        return range(a-1, b)
    def sub(self, a, b, pat, repl, expect=None, flags=0, note=''):
        """regex substitution on original lines a..b; returns count"""
        n = 0
        rx = re.compile(pat, flags)
        for i in self.rng(a, b):
            if self.L[i] is None: continue
            new, k = rx.subn(repl, self.L[i])
            if k:
                self.L[i] = new; n += k
        if expect is not None and n != expect:
            raise SystemExit('SUB %s lines %d-%d: %d matches, expected %s  [%s]' % (pat, a, b, n, expect, note))
        self.log.append((a, b, pat, n, note))
        return n
    def rep(self, a, b, old, new, expect=1, note=''):
        n = 0
        for i in self.rng(a, b):
            if self.L[i] is None: continue
            k = self.L[i].count(old)
            if k:
                self.L[i] = self.L[i].replace(old, new); n += k
        if expect is not None and n != expect:
            raise SystemExit('REP %r lines %d-%d: %d matches, expected %s [%s]' % (old[:70], a, b, n, expect, note))
        self.log.append((a, b, old[:40], n, note))
        return n
    def setline(self, a, text):
        self.L[a-1] = text
    def get(self, a):
        return self.L[a-1]
    def count(self, a, b, pat):
        rx = re.compile(pat); return sum(len(rx.findall(self.L[i])) for i in self.rng(a, b) if self.L[i] is not None)
    def show(self, a, b, pat, w=30):
        rx = re.compile(pat)
        for i in self.rng(a, b):
            if self.L[i] is None: continue
            for m in rx.finditer(self.L[i]):
                s = self.L[i]
                print('%5d: %s' % (i+1, s[max(0, m.start()-w):m.end()+w]))
    def save(self, path):
        open(path, 'w', encoding='utf-8').write('\n'.join(self.L))
    def changed(self):
        return [i+1 for i in range(len(self.L)) if self.L[i] != self.O[i]]
def tok(letter):
    """bare single-letter token (not part of a command or a word)"""
    return r'(?<![A-Za-z\\])' + letter + r'(?![A-Za-z])'
