def run_agent(question, model, tools, max_turns=5):
    """Drive the model until it stops requesting tools.
    Return its final text, or None if max_turns is reached.
    """
    message = [{'role':'user','content':question}]
    respond = model.messages.create(messages = message, tools = tools, max_turns = max_turns)
    message.append({'role': 'agent', 'content': respond.content})
    for i in range(max_turns-1):
        is_error = True
        if respond.stop_reason == 'end_turn':
            return respond.text
        else:
            for query in respond.tool_calls:
                try:
                    output = tools.call(query.name, query.input)

                except ToolError as e:
                    output = e
                    is_error = False
                
                message.append({'role': query.name, 'content': output, 'is_error':is_error})
                
        respond = model.messages.create(messages = message, tools = tools, max_turns = max_turns)
        message.append({'role': 'agent', 'content': respond.content})

    return None









    
    
