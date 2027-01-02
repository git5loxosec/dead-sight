s=open('test.py').read().split(' for label,code')[0]
exec(s+"""
 run('''$('start').click();update(.016,performance.now());gun.visible=false;lampOn=true;R.toneMappingExposure=1.55''')
 for k,c in [('south',[-7.4,1.5,7.51,-3,.96,7.51]),('north',[-2.7,1.5,-7.45,1,.96,-7.45]),('pane',[-6.55,1.5,1.65,-5.95,1.2,-.8]),('join',[-7.05,1.4,5.25,-8.23,1.15,6.87])]:
  data=run('const a='+str(c)+';C.position.set(...a.slice(0,3));C.lookAt(...a.slice(3));beamRange270=0;draw();return R.domElement.toDataURL()')
  open(k+'.png','wb').write(base64.b64decode(data.split(',')[1]))
 b.close()
""")
