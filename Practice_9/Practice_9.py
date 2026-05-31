from functools import wraps
import time

# Завдання 1. Функція, що повертає функцію
def outer():
    def inner():
        print("Hello from inner")
    return inner


# Завдання 2. Ручне обгортання функції
def wrapper_manual(func):
    def inner(name):
        print("Before function call")
        result = func(name)
        print("After function call")
        return result
    return inner


# Завдання 3. Декоратор логування
def logger(func):
    @wraps(func)
    def inner(*args, **kwargs):
        print(f"Calling function: {func.__name__}")
        result = func(*args, **kwargs)
        print(f"Result: {result}")
        return result
    return inner


# Завдання 4. Декоратор вимірювання часу
def timer(func):
    @wraps(func)
    def inner(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"Function {func.__name__} took {end_time - start_time:.6f} seconds")
        return result
    return inner


# Завдання 5. Декоратор перевірки аргументу
def positive_only(func):
    @wraps(func)
    def inner(*args, **kwargs):
        # Перевіряємо лише позиційні та іменовані числові значення
        all_args = list(args) + list(kwargs.values())
        for arg in all_args:
            if isinstance(arg, (int, float)) and arg <= 0:
                return "Error: arguments must be positive"
        return func(*args, **kwargs)
    return inner


# Завдання 6. Декоратор для *args і **kwargs
def debug_args(func):
    @wraps(func)
    def inner(*args, **kwargs):
        print(f"Arguments: args={args}, kwargs={kwargs}")
        return func(*args, **kwargs)
    return inner


# Завдання 7. Декоратор збереження метаданих
def simple_decorator_without_wraps(func):
    def inner(*args, **kwargs):
        return func(*args, **kwargs)
    return inner


# Завдання 8. Параметризований декоратор
def repeat(n):
    def decorator(func):
        @wraps(func)
        def inner(*args, **kwargs):
            for _ in range(n):
                func(*args, **kwargs)
        return inner
    return decorator


# Завдання 9. Параметризований логер
def log_with_prefix(prefix):
    def decorator(func):
        @wraps(func)
        def inner(*args, **kwargs):
            print(f"[{prefix}] Executing {func.__name__}")
            return func(*args, **kwargs)
        return inner
    return decorator


# Завдання 10. Проста middleware-обгортка
def middleware_simple(func):
    def inner(*args, **kwargs):
        print("Before request")
        result = func(*args, **kwargs)
        print("After request")
        return result
    return inner


# Завдання 11. Middleware для авторизації
def require_auth(func):
    def inner(user, *args, **kwargs):
        if not user.get("authenticated", False):
            return "Access denied"
        return func(user, *args, **kwargs)
    return inner


# Завдання 12. Middleware для обробки помилок
def handle_errors(func):
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as e:
            return f"Friendly error: {type(e).__name__} occurred"
    return inner


# Завдання 15. Rate limiting
def limit_calls(n):
    def decorator(func):
        count = 0  # Стан зберігається у замиканні
        @wraps(func)
        def inner(*args, **kwargs):
            nonlocal count
            if count >= n:
                return "Call limit exceeded"
            count += 1
            return func(*args, **kwargs)
        return inner
    return decorator


# Завдання 16. Кешування результатів
def simple_cache(func):
    cache = {}
    @wraps(func)
    def inner(*args):
        if args in cache:
            return cache[args]
        result = func(*args)
        cache[args] = result
        return result
    return inner


# Завдання 17. Middleware для валідації даних
def validate_name(func):
    def inner(data, *args, **kwargs):
        if "name" not in data or not data["name"]:
            return "Error: invalid or empty name"
        return func(data, *args, **kwargs)
    return inner


# Завдання 18. Декоратор як чиста трансформація поведінки
def to_uppercase_result(func):
    @wraps(func)
    def inner(*args, **kwargs):
        result = func(*args, **kwargs)
        if isinstance(result, str):
            return result.upper()
        return result
    return inner


# Завдання 19. Compose для декораторів
def compose_decorators(d1, d2):
    return lambda func: d1(d2(func))

def greet(name):
    return f"Hello, {name}"

@logger
def square(x):
    return x * x

@timer
def slow_sum(n):
    total = 0
    for i in range(n):
        total += i
    return total

@positive_only
def multiply(a, b):
    return a * b

@debug_args
def greet_prefix(name, prefix="Hello"):
    return f"{prefix}, {name}"

@repeat(3)
def say_hi():
    print("Hi")

@log_with_prefix("INFO")
def run_task():
    return "Done"

def handle_request_base():
    return "OK"

def divide(a, b):
    return a / b

@positive_only
@timer
@logger
def process_data(x):
    return x * 2

@limit_calls(3)
def ping():
    return "pong"

@simple_cache
def cached_square(x):
    print("Calculating...")
    return x * x

if __name__ == "__main__":

    # --- Завдання 1 ---
    print("--- Завдання 1 ---")
    fn = outer()
    fn()


    # --- Завдання 2 ---
    print("\n--- Завдання 2 ---")
    wrapped_greet = wrapper_manual(greet)
    print(wrapped_greet("Yana"))


    # --- Завдання 3 ---
    print("\n--- Завдання 3 ---")
    square(5)


    # --- Завдання 4 ---
    print("\n--- Завдання 4 ---")
    slow_sum(100000)


    # --- Завдання 5 ---
    print("\n--- Завдання 5 ---")
    print(f"multiply(2, 3): {multiply(2, 3)}")
    print(f"multiply(-2, 3): {multiply(-2, 3)}")


    # --- Завдання 6 ---
    print("\n--- Завдання 6 ---")
    greet_prefix("Alice", prefix="Welcome")


    # --- Завдання 7 ---
    print("\n--- Завдання 7 ---")
    @simple_decorator_without_wraps
    def dummy_func(): pass
    print(f"Without wraps: {dummy_func.__name__}")
    print(f"With wraps: {square.__name__}")


    # --- Завдання 8 ---
    print("\n--- Завдання 8 ---")
    say_hi()


    # --- Завдання 9 ---
    print("\n--- Завдання 9 ---")
    run_task()


    # --- Завдання 10 ---
    print("\n--- Завдання 10 ---")
    middleware_request = middleware_simple(handle_request_base)
    print(middleware_request())


    # --- Завдання 11 ---
    print("\n--- Завдання 11 ---")
    dashboard_auth = require_auth(lambda u: f"Welcome, {u['name']}")
    print(dashboard_auth({"name": "Alice", "authenticated": True}))
    print(dashboard_auth({"name": "Bob", "authenticated": False}))


    # --- Завдання 12 ---
    print("\n--- Завдання 12 ---")
    safe_divide = handle_errors(divide)
    print(f"Success divide: {safe_divide(10, 2)}")
    print(f"Fail divide: {safe_divide(10, 0)}")


    # --- Завдання 13 ---
    print("\n--- Завдання 13 ---")
    process_data(5)


    # --- Завдання 14 ---
    print("\n--- Завдання 14 ---")
    def handle_request_target(): return "Response OK"
    # Ланцюжок: log -> auth -> error
    manual_chain = middleware_simple(require_auth(handle_errors(lambda u: handle_request_target())))
    print(manual_chain({"authenticated": True}))


    # --- Завдання 15 ---
    print("\n--- Завдання 15 ---")
    print(ping())
    print(ping())
    print(ping())
    print(ping())


    # --- Завдання 16 ---
    print("\n--- Завдання 16 ---")
    print(cached_square(5))
    print(cached_square(5))  # Повідомлення Calculating... не виведеться


    # --- Завдання 17 ---
    print("\n--- Завдання 17 ---")
    create_user_endpoint = validate_name(lambda d: f"User {d['name']} created")
    print(create_user_endpoint({"name": "Alice"}))
    print(create_user_endpoint({"name": ""}))


    # --- Завдання 18 ---
    print("\n--- Завдання 18 ---")
    @to_uppercase_result
    def get_msg(): return "hello string"
    print(get_msg())


    # --- Завдання 19 ---
    print("\n--- Завдання 19 ---")
    composed_dec = compose_decorators(logger, timer)
    @composed_dec
    def simple_task(): return 42
    simple_task()


    # --- Завдання 20. Functional Request Processing Engine ---
    print("\n--- Завдання 20 ---")
    def core_engine(user, value):
        if value == 999:
            raise ValueError("Core system failure")
        return f"Processed value: {value}"

    # Черговість: логер -> перевірка авторизації -> таймер -> обробка помилок -> перевірка додатного значення
    engine_chain = logger(require_auth(timer(handle_errors(positive_only(core_engine)))))

    user_valid = {"name": "Yana", "authenticated": True}
    user_invalid = {"name": "Guest", "authenticated": False}

    print("\nСценарій 1: Авторизований і коректні дані")
    print(engine_chain(user_valid, 42))

    print("\nСценарій 2: Неавторизований користувач")
    print(engine_chain(user_invalid, 42))

    print("\nСценарій 3: Від'ємне значення")
    print(engine_chain(user_valid, -10))

    print("\nСценарій 4: Помилка всередині функції")
    print(engine_chain(user_valid, 999))
