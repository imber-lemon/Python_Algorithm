# def divide(divident, divider):
#     c = 0
#     if (divident >= 1 and divider >= 1) or (divident < 0  and divider < 0):
#         if divident < 0:
#             divident *= -1
#             divider *= -1
#
#         while divident >= divider:
#             divident -= divider
#             c += 1
#
#         return c
#     else:
#         divident = abs(divident)
#         divider = abs(divider)
#
#         while divident >= divider:
#             divident -= divider
#             c += 1
#
#         return -c
#
# print(divide(7, -2))

# def divide(divident, divider):
#     c = 0
#     if (divident + divider) > divident:
#         if divident > 0:
#             while divident >= divider:
#                 divident -= divider
#                 c += 1
#             return c
#         else:
#             while divident <= -divider:
#                 divident += divider
#                 c += 1
#             return -c
#     else:
#         if divident > 0:
#             while divident >= -divider:
#                 divident += divider
#                 c += 1
#             return -c
#         else:
#             while divident <= divider:
#                 divident -= divider
#                 c += 1
#                 print(c)
#             return c
# # print(divide(-2147483648, -1))
#
# print(2147483648 // 3)

def divide(dividend, divisor):
    res = 0
    c = 0
    num = ''
    dividend = str(dividend)
    for i in range(len(dividend)):
        num += dividend[i]
        if int(num) % divisor == 0:
            while num > divisor:
                num -= divisor
                c += 1
            res += c * 10 ** (len(dividend) - i)
    return res
print(divide(2147483648, 3))