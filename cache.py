from model import project

class KVCache:
    def __init__(self, max_len):
        self.k = [None] * max_len
        self.v = [None] * max_len
        self.n = 0
    
    def append(self, token, hashmap):
        vec = project(token)
        hashmap["proj"] += 1
        self.k[self.n] = vec
        self.v[self.n] = vec
        self.n += 1
    
def generate(prompt, n, hashmap=None):
    if hashmap is None:
        hashmap = {"proj: 0"}
    cache = KVCache(len(prompt+n))
    text = list(prompt)
    for token in prompt:
        cache.append(token, hashmap)
    for i in range(n):
        text.append(pick(attend(cache.k[:cache.n])))
        if i != n - 1:
            cache.append(text[-1], hashmap)
    return text