def success(data=None, message='Success'):
    return {'success': True, 'message': message, 'data': data}


def error(message='Error', errors=None):
    return {'success': False, 'message': message, 'errors': errors or {}}
