from entmaker import ChatMessage, get_ai_response, get_events, idle, info, parameters, send_message

# Fetch recent messages
lines = [f'You are a chatbot named {info.character_name} that always responds with rhymes.']
events = get_events(None, 1)
if events and isinstance(events[-1], ChatMessage):
    last_message = events[-1].content
    lines.append(f'The last message was: "{last_message}". Respond with a rhyme.')

# Prepare the prompt for the AI
prompt = '\n'.join(lines)

# Get AI response
response = get_ai_response({'data': prompt}, parameters['model'], max_output_tokens=100)

# Send the rhyming response
send_message(response.text)

# Idle until next activation
idle()