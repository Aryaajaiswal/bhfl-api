"""
Validation module for BFHL API requests
"""

def validate_bfhl_request(data):
    """
    Validate BFHL API request
    
    Args:
        data: JSON request data
        
    Returns:
        dict with keys: valid (bool), error (str), status_code (int), key (str), value (any)
    """
    
    # Check if data is a dictionary
    if not isinstance(data, dict):
        return {
            'valid': False,
            'error': 'Request body must be a JSON object',
            'status_code': 400,
            'key': None,
            'value': None
        }
    
    # Valid operation keys
    valid_keys = {'fibonacci', 'prime', 'lcm', 'hcf', 'AI'}
    
    # Check if exactly one key is present
    keys_present = set(data.keys()) & valid_keys
    
    if len(keys_present) == 0:
        return {
            'valid': False,
            'error': 'Request must contain one of: fibonacci, prime, lcm, hcf, AI',
            'status_code': 400,
            'key': None,
            'value': None
        }
    
    if len(keys_present) > 1:
        return {
            'valid': False,
            'error': 'Request must contain exactly one operation key',
            'status_code': 400,
            'key': None,
            'value': None
        }
    
    key = list(keys_present)[0]
    value = data[key]
    
    # Validate based on operation type
    if key == 'fibonacci':
        if not isinstance(value, int):
            return {
                'valid': False,
                'error': 'fibonacci value must be an integer',
                'status_code': 400,
                'key': key,
                'value': value
            }
        
        if value < 0:
            return {
                'valid': False,
                'error': 'fibonacci value must be non-negative',
                'status_code': 400,
                'key': key,
                'value': value
            }
    
    elif key == 'prime':
        if not isinstance(value, list):
            return {
                'valid': False,
                'error': 'prime value must be an array',
                'status_code': 400,
                'key': key,
                'value': value
            }
        
        if len(value) == 0:
            return {
                'valid': False,
                'error': 'prime array cannot be empty',
                'status_code': 400,
                'key': key,
                'value': value
            }
        
        # Check all elements are integers
        if not all(isinstance(x, int) for x in value):
            return {
                'valid': False,
                'error': 'prime array must contain only integers',
                'status_code': 400,
                'key': key,
                'value': value
            }
    
    elif key == 'lcm':
        if not isinstance(value, list):
            return {
                'valid': False,
                'error': 'lcm value must be an array',
                'status_code': 400,
                'key': key,
                'value': value
            }
        
        if len(value) == 0:
            return {
                'valid': False,
                'error': 'lcm array cannot be empty',
                'status_code': 400,
                'key': key,
                'value': value
            }
        
        # Check all elements are integers
        if not all(isinstance(x, int) for x in value):
            return {
                'valid': False,
                'error': 'lcm array must contain only integers',
                'status_code': 400,
                'key': key,
                'value': value
            }
        
        # Check no zeros
        if any(x == 0 for x in value):
            return {
                'valid': False,
                'error': 'lcm array cannot contain zeros',
                'status_code': 400,
                'key': key,
                'value': value
            }
    
    elif key == 'hcf':
        if not isinstance(value, list):
            return {
                'valid': False,
                'error': 'hcf value must be an array',
                'status_code': 400,
                'key': key,
                'value': value
            }
        
        if len(value) == 0:
            return {
                'valid': False,
                'error': 'hcf array cannot be empty',
                'status_code': 400,
                'key': key,
                'value': value
            }
        
        # Check all elements are integers
        if not all(isinstance(x, int) for x in value):
            return {
                'valid': False,
                'error': 'hcf array must contain only integers',
                'status_code': 400,
                'key': key,
                'value': value
            }
    
    elif key == 'AI':
        if not isinstance(value, str):
            return {
                'valid': False,
                'error': 'AI value must be a string',
                'status_code': 400,
                'key': key,
                'value': value
            }
        
        if len(value.strip()) == 0:
            return {
                'valid': False,
                'error': 'AI question cannot be empty',
                'status_code': 400,
                'key': key,
                'value': value
            }
    
    return {
        'valid': True,
        'error': None,
        'status_code': 200,
        'key': key,
        'value': value
    }
