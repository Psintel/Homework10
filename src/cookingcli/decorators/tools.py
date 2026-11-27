import functools

def log_calls(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"[LOG] Name: {func.__name__}")
        print(f"[LOG] Arguments: {args}")
        result = func(*args, **kwargs)
        print(f"[LOG] Result: {result}")
        return result
    return wrapper

def count_calls(func):
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        return func(*args, **kwargs)
    wrapper.call_count = 0
    return wrapper

def retry(exceptions, times = 3):
    def decorator(func):
        def wrapper(*args, **kwargs):
            attempt = 0
            while attempt < times - 1:
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    print(f"[ERR] Error: {e}")
                attempt += 1
            return func(*args, **kwargs)
        return wrapper
    return decorator



