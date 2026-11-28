from model import project, attend, pick

def generate(prompt, n, hashmap=None):
    if hashmap is None:
        hashmap = {"proj: 0"}
    text = list(prompt)
    for i in range(n):
        vecs = [project(token) for token in text]
        hashmap["proj"] += len(text)
        text.append(pick(attend(vecs)))
    return text