W=100; OFF=3
def line(*items):
    r=[' ']*W
    for x,s in items:
        for i,c in enumerate(s): r[x+OFF+i]=c
    return ''.join(r).rstrip()
S=(-2,"|  |")
L=[
("+30.0", line((-2,"|LT|"),(2,"#"),(5,"(top landing: main path continues)"))),
("+21.6", line(S,(2,"#"),(17,"/^^^^\\"))),
("+17.6", line(S,(17,"|_**_|"),(25,"LF loft floor, ** = reward"))),
("+17.4", line((-2,"|LC|"))),
("+17.0", line(S,(2,"---"),(17,"|"),(22,"|"),(25,"SL broken balcony (window 17-21 m above it)"))),
("+16.4", line(S,(2,"#"),(7,"----"),(13,"----"),(17,"|"),(22,"|"),(25,"P1, P2 pier tops"))),
("+13.6", line(S,(2,"#"),(8,"II"),(14,"II"),(17,"|____|"),(25,"TF inner floor (4 m drop from LF)"))),
("+7.0 ", line(S,(2,"#"),(4,"/////////////"),(17,"| S  |"),(25,"RF chapel roof; S spiral stair; H ladder; D door"))),
("+0.0 ", line((-3,"_"),(-2,"|LB|"),(2,"_____H_____________"),(17,"|_D__|"),(23,"____"))),
]
print("  y m  "+line((-2,"-2"),(2,"2"),(6,"6"),(10,"10"),(14,"14"),(18,"18"),(22,"22  x m")))
for a,b in L: print(f"{a:6} {b}")
