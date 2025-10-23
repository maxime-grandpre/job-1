def luke(notes):
    res=[]
    for n in notes:
        if n>=40 and 5-(n%5)<3:
            n+=5-(n%5)
        res+=[n]
    return res

print(luke([84,82,29,57,38,73,67,99,100]))
