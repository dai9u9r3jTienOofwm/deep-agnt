def first_call(llm, question, system, max_tokens=100):
    """Ask one question. Return the text, the stop reason and the token counts."""
    message = [{'role': 'user', 'content': question}]

    respond = llm.messages.create(system = system,messages = message,max_tokens = max_tokens)

    return {
        'text': respond.text,
        'stop_reason': respond.stop_reason,
        'input_tokens': respond.usage.input_tokens,
        'output_tokens': respond.usage.output_tokens
    }

