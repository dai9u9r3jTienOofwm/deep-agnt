def format_chat(messages):
    """The prompt string, ready for the assistant to continue."""
    return tokenizer.apply_chat_template(messages,tokenize=False,add_generation_prompt=True)


def format_for_training(messages):
    """The full conversation including the assistant's reply."""
    return tokenizer.apply_chat_template(messages,tokenize=False,add_generation_prompt=False)
