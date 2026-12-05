S = input().split(" ")

def press(cur, button):
    out = 0
    if button[1]=="*":
        out= cur * int(button[2:-1])
    elif button[2]=="-":
        out= int(str(cur).replace(button[1],button[-2]))
    elif button[1].isdigit():
        out= int(str(cur)+button[1])
    elif button[1] == "/":
        out= cur // int(button[2:-1])
    elif button[1] =="o":
        out= int(oct(cur)[2:])
    else:
        out= int("0"+(str(cur))[:-1])
    return out if len(str(out)) <=4 else cur

seen = {0} 
q = [0]

for n in q:
    for m in S:
        if press(n,m) not in seen:
            q.append((press(n,m)))
            seen.add((press(n,m)))
            
print(sum(seen))
