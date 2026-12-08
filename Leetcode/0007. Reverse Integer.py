def rev_int(x):
    if len(str(abs(x))) < 10 or (len(str(abs(x))) == 10 and -2147483648 <= x <= 2147483647):
        res = ''
        if x >= 0:
            x = str(x)
            for i in range(len(x) - 1, -1, -1):
                if int(x[i]) == 0 and res == '':
                    pass
                else:
                    res += x[i]
            if len(res) > 0 and (len(res) < 10 or (len(res) == 10 and int(res) <= 2147483647)):
                return int(res)
        else:
            x *= -1
            x = str(x)
            for i in range(len(x) - 1, -1, -1):
                if x[i] == '0' and res == '':
                    pass
                else:
                    res += x[i]
            if len(res) > 0 and (len(res) < 10 or (len(res) == 10 and int(res) <= 2147483648)):
                return -1 * int(res)
    return 0
print(rev_int(-321))
