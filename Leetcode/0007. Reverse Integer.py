def rev_int(num):
    if x >= -2 ** 31 and x <= 2 ** 31 - 1:
        res = ''
        if x > 0:
            x = str(x)
            for i in range(len(x) - 1, -1, -1):
                if int(x[i]) == 0 and res == '':
                    pass
                else:
                    res += x[i]
            if len(res) < 10 or (len(res) == 10 and res <= '2147483648') and len(res) > 0:
                return int(res)
        else:
            x *= -1
            x = str(x)
            for i in range(len(x) - 1, -1, -1):
                if x[i] == '0' and res == '':
                    pass
                else:
                    res += x[i]
            if len(res) < 10 or (len(res) == 10 and res <= '2147483648') and len(res) > 0:
                return -1 * int(res)
print(rev_int(-123))