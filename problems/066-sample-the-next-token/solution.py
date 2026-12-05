import math

def softmax(z, temperature):
    max_logit = max(z)
    exps = [math.exp((i - max_logit) / temperature) for i in z]
    total = sum(exps)          
    return [e / total for e in exps]  

def next_token_probs(logits, temperature=1.0, top_p=1.0):
    """Turn logits into probabilities, applying temperature and top-p."""
    if temperature == float(0):
        m = max(logits)
        k = logits.index(m)                              
        return [1.0 if j == k else 0.0 for j in range(len(logits))]
    probs = softmax(logits,temperature)

    if top_p == float(1):
        return probs

    rank = sorted(range(len(probs)), key=lambda i: (-probs[i], i))
    p = 0
    out = []
    for i in range(len(rank)):
        if p >= top_p:
            out.append(float(0))
        else:
            prob = probs[rank[i]]
            p += prob
            out.append(prob)

    return [i / sum(out) for i in out]
    


def sample(probs, u):
    """The index chosen by a uniform number u in [0, 1)."""
    sum_prob = 0
    for i in range(len(probs)):
        sum_prob += probs[i]
        if sum_prob > u:
            return i

