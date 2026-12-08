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

def divide(divident, divider):
    c = 0
    if divident + divider > divident:
        if divident > 0:
            while divident >= divider:
                divident -= divider
                c += 1
        else:

