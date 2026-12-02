SEQ = "roygbv"
prog = ""
hm = {
    "r": 1,
    "o": 2,
    "y": 3,
    "g": 4,
    "b": 5,
    "v": 6
}
sl = len(SEQ)
with open("inp.txt") as f:
    for l in f.readlines():
        l = l.replace("\n", "")
        prog += l

def pt1(SEQ,prog):
    steps = 0
    curr = hm["r"]
    for step in prog:
        if hm[step] <= curr:
            steps += sl - curr + hm[step]
            curr = hm[step]
        else:
            steps += hm[step] - curr
            curr = hm[step]
    print(steps)

def pt2(SEQ,prog):
    prio = {
        "r": 7,
        "o": 2,
        "y": 3,
        "g": 4,
        "b": 5,
        "v": 6
    }
    p = [v for v in prog]
    prog = sorted(p,key=lambda x: prio[x], reverse=True)
    pt1(SEQ,prog)

pt2(SEQ,prog)