def success_response(data=None, message="Success"):
    return {
        "status": True,
        "data": data or {},
        "message": message
    }

def error_response(message="Error"):
    return {
        "status": False,
        "data": {},
        "message": message
    }
