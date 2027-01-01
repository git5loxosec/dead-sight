from read import *
s=(old/'game.js').read_text()
def sub(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
params=json.loads(P('best.json').read_text()) if P('best.json').exists() else [.7,.6,.24,.18,19,.021]
sub('const filter=new T.ShaderMaterial({','const calibration270='+json.dumps(params)+'\nconst filter=new T.ShaderMaterial({')
sub('uniforms:{frameColor:{value:buffer.texture}', 'uniforms:{grade270:{value:new T.Vector4(...calibration270.slice(0,4))},frameColor:{value:buffer.texture}')
sub(' uniform float second,lens,bodyCam263;', ' uniform float second,lens,bodyCam263;\n uniform vec4 grade270;')
sub(' uniform float bodyCam263;', ' uniform float bodyCam263;\n uniform vec4 grade270;')
# Same lens in both render paths. Constrain the outer corner to the source texture.
sub('float glass=.715+radial*(.193+.092*radial);','float glass=grade270.x+radial*(1.-grade270.x)*(.64+.36*radial);')
sub('.715+r*(.193+.092*r)','grade270.x+r*(1.-grade270.x)*(.64+.36*r)')
sub('vec3 high=clamp(rgb+detail*0.7762919*detailMask,lo-margin,hi+margin);','''// Keep detail in midtones while avoiding bright halos on railings.
 float clarity=grade270.y*(1.-.46*radial)*smoothstep(.001,.023,lum);
 vec3 high=clamp(rgb+detail*clarity*detailMask,lo-margin,hi+margin);''')
sub('gl_FragColor=vec4(max(rgb,vec3(0.)),1.);','''float shadow=1.-smoothstep(.012,.32,lum);
 float peak=max(rgb.r,max(rgb.g,rgb.b));
 rgb*= (1.+grade270.z*shadow)/(1.+grade270.w*max(peak-.63,0.));
 gl_FragColor=vec4(max(rgb,vec3(0.)),1.);''')
sub('gl_FragColor=vec4(texture2D(frameColor,uv).rgb,1.);','''vec3 col=texture2D(frameColor,uv).rgb;
 float peak=max(col.r,max(col.g,col.b));
 col*=(1.+grade270.z*(1.-smoothstep(.012,.32,dot(col,vec3(.2126,.7152,.0722)))))/(1.+grade270.w*max(peak-.63,0.));
 gl_FragColor=vec4(col,1.);''')
sub('(.003+.012*max(0.,band)+bodyCam263*.007*(1.-luminance))','(.002+.009*max(0.,band)+bodyCam263*.004*(1.-luminance))')
sub('k=19,decay=Math.exp(-k*dt)','k=calibration270[4],decay=Math.exp(-k*dt)')
sub('-.018*strike','-calibration270[5]*strike')
sub('m.mountYaw+=weight*(.006*v','m.mountYaw+=weight*(.0054*v')
sub('m.pitch+=weight*(.011*strike','m.pitch+=weight*(.009*strike')
# Move weapon light with a distance-limited toe-in. Smooth transitions on door edges.
sub('const beamDirection=new V()','const beamDirection=new V()\nlet beamRange270=0')
sub('beam269.intensity=0;return','beam269.intensity=0;beamRange270=0;return')
sub('beam269.distance=clamp(hit*1.55+1,2,14)\n beam269.intensity=Math.min(32,3.6+hit*hit*1.68)*(1-.46*compression)','''beamRange270=beamRange270?ease(beamRange270,hit,Math.min(frameDelta,.055),hit<beamRange270?32:10):hit
 const reach=Math.min(hit+.35,beamRange270)
 beam269.angle=.315+.087*(1-smooth((reach-.45)/2.6))
 beam269.distance=clamp(hit*1.47+.94,1.6,14)
 beam269.intensity=Math.min(39,.58+reach*reach*1.98)*(1-.39*compression)''')
sub('const target259=secondMap?1.19-irradiated*.405','''const nearLight=lampOn&&beamRange270>0?1-smooth((beamRange270-.4)/3.4):0
 const target259=secondMap?1.19-irradiated*.405-.083*nearLight''')
sub('float edge=1.-.21*','float edge=1.-.265*')
sub('outgoingLight*=bounce*mix(edge,field.a,foot);','''// Indirect occlusion fades above the baseboard.
    float contact=(1.-field.a)*(1.-smoothstep(.06,.72,roomPos.y));
    outgoingLight*=bounce*mix(edge*(1.-.24*contact),field.a,foot);''')
sub('outgoingLight+=diffuseColor.rgb*vec3(.79,.65,.48)*field.b*foot*field.a;','''outgoingLight+=diffuseColor.rgb*vec3(.81,.68,.50)*field.b*field.a*(foot+.065*(1.-foot)*edge);''')
(dst/'game.js').write_text(s)
for k in ['index.html','load.js']:(dst/k).write_text((old/k).read_text().replace('content="269"','content="270"').replace('?v=269','?v=270'))
sp.run(['node','pwa.cjs'],check=True)
