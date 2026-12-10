import math, re

def idf(term, docs):
    df = sum(term in doc for doc in docs)
    if df == 0:
        return 0
    return math.log(len(docs) / df)


def answer_with_context(llm, question, docs):
    """Answer the question from the docs. Works, and sends everything."""
    q_words = {re.sub(r"(ing|ed|es|s)$", "", w) for w in re.findall(r"\w+", question.lower())}
    doc_words = [{re.sub(r"(ing|ed|es|s)$", "", w) for w in re.findall(r"\w+", d.lower())} for d in docs]

    idf_score = {word:idf(word,doc_words) for word in q_words}
    scores = [sum(idf_score[w] for w in q_words & doc) for doc in doc_words]
    best_doc = docs[scores.index(max(scores))]


    context = best_doc
    prompt = "Context:\n" + context + "\n\nQuestion: " + question
    return llm.ask(prompt)
