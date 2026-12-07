def count_tokens(text):
    """Number of tokens, excluding any special tokens."""
    return len(tokenizer.convert_ids_to_tokens(tokenizer.encode(text, add_special_tokens=False)))


def roundtrip(text):
    """Encode then decode, returning the original text."""
    en = tokenizer.encode(text, add_special_tokens=False)
    return tokenizer.decode(en, skip_special_tokens=True)


def token_strings(text):
    """The individual tokens, in order, as strings."""
    return tokenizer.convert_ids_to_tokens(tokenizer.encode(text, add_special_tokens=False))
