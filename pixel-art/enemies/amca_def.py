
# ---------------- second boss: Korkunç Amca (party hats, blue shades, black funnel-neck sweater, grumpy pout) ----------------
E["amca"] = dict(pal='''SKIN="#dcaa82"; SKIN_S="#b47e5a"
SW="#24242c"; SW_S="#16161c"; SW_H="#3c3c48"
SLV=SW_H; SLV_S=SW_S; BODY=SW_S; BODY_S="#0e0e12"
JN="#3a3c48"; JN_S="#282a34"; JN_H="#525566"; SH="#18181c"; SH_H="#4a4a54"
HAIR="#3a3634"; GRAYH="#6e6a66"; STUB="#7a6656"; BLUE="#2f86e0"; BLUE_S="#1c5cae"; LENS="#1a2230"
L1, L2 = 13, 12
ARM_U, ARM_F = 10, 9''', torso='''    P([(23,27),(43,27),(45,31),(45,53),(21,53),(21,31)],SW)
    R(21,31,22,52,SW_S); R(21,51,45,53,SW_S); R(39,33,42,45,SW_H)
    R(27,24,40,30,SW); R(27,24,28,30,SW_S); R(39,24,40,30,SW_H)
    R(29,29,38,29,SW_S); R(36,26,37,27,"#c8c8d4"); px(36,26,"#ffffff")''', head='''    s.ellipse(25+ox,9+oy,39+ox,25+oy,SKIN)
    R(25,14,26,20,SKIN_S); pts([(24,16),(24,17)],SKIN); px(24,18,SKIN_S)
    pts([(27,20),(28,22),(29,23),(31,24),(33,24),(36,24),(38,22),(38,20),(30,22),(37,23)],STUB)
    px(35,18,SKIN_S); px(36,19,SKIN_S)
    R(32,21,37,21,"#6a3a34"); px(31,22,"#6a3a34"); px(38,22,"#6a3a34")
    R(33,22,36,22,"#b8705c")
    R(27,14,40,14,BLUE); R(28,15,32,17,BLUE); R(35,15,39,17,BLUE); px(33,15,BLUE); px(34,15,BLUE)
    R(29,15,31,16,LENS); R(36,15,38,16,LENS); px(29,15,"#4a5a74"); px(36,15,"#4a5a74"); R(25,14,26,14,BLUE_S)
    P([(24,13),(24,9),(27,7),(34,6),(39,7),(41,10),(41,13),(38,11),(31,11),(27,12),(26,15),(24,15)],HAIR)
    pts([(26,9),(30,8),(35,8),(39,9),(25,12),(40,12)],GRAYH)
    P([(23,9),(30,8),(24,-3)],"#f4a8c4"); s.line(24+ox,6+oy,28+ox,4+oy,"#ffffff"); px(25,1,"#f06aa0")
    for x,y in ((22,9),(24,10),(26,10),(28,9),(30,9),(21,7)): s.circle(x+ox,y+oy,1,"#f05aa0",fill=True)
    s.circle(24+ox,-4+oy,2,"#f05aa0",fill=True)
    P([(31,8),(41,9),(43,-4)],"#f2f2ee")
    for i,c in enumerate(["#e84a4a","#f2a23a","#f2e04a","#4ac06a","#3a8ae8","#a05ae0"]): s.line(33+i+ox,7+oy,42+ox,-3+oy+i//3,c)
    for x,y,c in ((31,9,"#5ab0f0"),(33,10,"#f05aa0"),(35,10,"#e84a4a"),(37,10,"#5ab0f0"),(39,10,"#f05aa0"),(41,10,"#e84a4a")): s.circle(x+ox,y+oy,1,c,fill=True)
    s.circle(43+ox,-5+oy,2,"#e83a3a",fill=True)''')
