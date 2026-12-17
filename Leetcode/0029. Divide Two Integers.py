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
    if (dividend > 0 and divisor < 0) or (dividend < 0 and divisor > 0):
        k = -1
    else:
        k = 1
    res = ''
    num = ''
    zer = ''
    dividend = str(abs(dividend))
    divisor = abs(divisor)
    for i in range(len(dividend)):
        num += dividend[i]
        if int(num) >= divisor:
            c = 0
            while int(num) >= divisor:
                num = str(int(num) - divisor)
                c += 1
            res += str(c)
        elif res != '':
            res += '0'
    if res == '':
        return 0
    if k == 1:
        return int(res)
    else:
        return -int(res)
print(divide(2121, 21))