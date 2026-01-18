def factorial(n):
    if n < 0:
        raise ValueError
    if not float(n).is_integer():
        raise ValueError

    result = 1
    for i in range(1, n + 1):
        result *= i
    return result



def summarize(x: int, y: int) -> int:
    if x == 0:
        return 0
    if x == 1:
        raise ValueError("Не для единицы")
    return x + y



# def test_function(func, expected, *args, **kwargs):
#     try:
#         result = func(*args, **kwargs)
#         assert result == expected
#         print('Тест проходит')
#     except AssertionError:
#         print('Тест провален')
#     except Exception:
#         print('Вылетело исключение')
#
# test_function(summarize, 12, 5, 7)
# test_function(summarize, 7, 0, 7)
# test_function(summarize, 8, 1, 7)
# test_function(summarize, -2, 5, -7)







