import json
def validate_response(raw, schema):
    """Parse and validate a model's JSON reply against a {field: type} schema.

    Return the cleaned dict, or None if it cannot be trusted.
    """
    
    types = set(schema.keys())

    try:
        cleaned = json.loads(raw)
    except json.JSONDecodeError:
        return None

    if type(cleaned).__name__ != 'dict' or not types.issubset(set(cleaned.keys())):
        return None

    final =  {key:cleaned[key] for key in types if type(cleaned[key]) == schema[key]} 

    if len(final) != len(schema):
        return None
    return final
    
