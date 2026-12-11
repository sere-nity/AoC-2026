with open("inputs/day05.txt") as f: 
    input_text = f.read()




def press(value, op):
    if op == "oct":
        return int(oct(value)[2:])

    elif op == "bksp":
        s = str(value)[:-1]
        return int(s) if s else 0

    elif "->" in op:
        a, b = op.split("->")
        return int(str(value).replace(a, b))

    elif op[0] == "*":
        return value * int(op[1:])

    elif op[0] == "/":
        return value // int(op[1:])

    else:
        if value == 0:
            return int(op)
        return int(str(value) + op)


ops = [tok[1:-1] for tok in input_text.split()]

seen = {0}       # no buttons pushed
frontier = {0}

for _ in range(3):
    nxt = set()
    for v in frontier:
        for op in ops:
            nxt.add(press(v, op))
    seen |= nxt
    frontier = nxt

print(sum(seen))