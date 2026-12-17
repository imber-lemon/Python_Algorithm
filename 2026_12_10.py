def s(a, b, m):
    if a + b >= 77:
        return m % 2 == 0
    elif m == 0:
        return 0
    h = [s(a + 1, b, m - 1), s(a * 2, b, m - 1), s(a, b + 1, m - 1), s(a, b * 2, m - 1)]
    return any(h) if m % 2 != 0 else all(h)
# print([i for i in range(1, 69) if s(8, i, 2)])
print([i for i in range(1, 69) if not s(8, i, 1) and s(8, i, 3)])
print([i for i in range(1, 69) if not s(8, i, 2) and s(8, i, 4)])

# lst = []
# for n1 in range(1, 9):
#     for n2 in range(0, 9):
#         for n3 in range(0, 9):
#             for n4 in range(0, 9):
#                 for n5 in range(0, 9):
#                     if n1 > n2 > n3 > n4 > n5:
#                         lst.append(str(n1) + str(n2) + str(n3) + str(n4) + str(n5))
# print(lst)
# print(len(lst))

# def make_r(n):
#     num = bin(n)[2:]
#     if len(num) < 8:
#         num = "0" * (8 - len(num)) + num
#     lst = []
#     for i in num:
#         lst.append(i)
#     for i in range(len(lst)):
#         if lst[i] == "0":
#             lst[i] = "1"
#         else:
#             lst[i] = "0"
#     num2 = ""
#     for i in lst:
#         num2 += i
#     num2 = int(num2, 2)
#     return num2 - n
#
# for i in range(100000):
#     if make_r(i) == 111:
#         print(i)
