def rev_int(num):
    res = ''
    if num > 0:
        num = str(num)
        for i in range(len(num)-1, -1, -1):
            if int(num[i]) == 0 and res == '':
                pass
            else:
                res += num[i]
        return int(res)
    else:
        num *= -1
        num = str(num)
        for i in range(len(num)-1, -1, -1):
            if num[i] == '0' and res == '':
                pass
            else:
                res += num[i]
        return int(res) * -1
print(rev_int(-123))