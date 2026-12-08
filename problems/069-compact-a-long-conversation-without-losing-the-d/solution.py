def compact(llm, messages, keep_last=4):
    """Summarise the old turns, keep the recent ones. Returns a new list."""
    if len(messages) <= keep_last:
        return messages
    
    old_message = messages[:-keep_last]
    recent = messages[-keep_last:]
    contents = ""
    for message in old_message:
        contents +=(message['role'] + ': ' + message['content'] + '\n')

    prompt = f"Your task is to summarize a conversation between user and Ai agent into one sentence, while preserving all settled decisions, exact names, dates, locations  and other specific facts. Here are the conversation:\n {contents}"

    context = llm.ask(prompt,max_tokens=4096)

    return [
        turn('user',context),
        turn('assistant',"Understood. I'll use this summary as context."),
        *recent
    ]
    


