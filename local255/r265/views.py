s=open('test.py').read()
s=s[:s.index("('living'")]+"""('north','C.position.set(6,1.55,-10);C.lookAt(2.7,1,-10.4)'),('hall','C.position.set(0,1.55,1);C.lookAt(-9,1,1)'),('bed','C.position.set(-2,1.55,4.9);C.lookAt(-6,1,4.8)'),('east','C.position.set(4,1.55,-2);C.lookAt(6.8,1,-6)'),('lounge','C.position.set(4,1.55,6);C.lookAt(7,1,3)')"""+s[s.index(']:\n  run(code)'):]
exec(s)
