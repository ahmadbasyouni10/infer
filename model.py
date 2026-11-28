import math

EMB = [
    (1.0, 0.0),
    (0.0, 1.0),
    (1.0, 1.0),
    (-1.0, 1,0)
]

def project(token):
    return EMB[token]

def attend(vecs):
    query = vecs[-1]
    dots = [query[0] * key[0] + query[1] * key[1] for key in vecs]
    peak = max(dots)
    weights = [math.exp(dot - peak) for dot in dots]
    total = sum(weights)
    weights = [weight / total for weight in weights]
    ctx = [
        sum(weights[i] * vecs[i][0] for i in range(len(vecs))),
        sum(weights[i] * vecs[i][1] for i in range(len(vecs)))
    ]
    return [ctx[0] * emb[0] + ctx[1] * emb[1] for emb in EMB]

def pick(scores):
    return max(range(len(scores)), key=lambda i: scores[i])

prompt = [0, 1]
vecs = [project(token) for token in prompt]
scores = attend(vecs)
print(scores)
print(pick(scores))
