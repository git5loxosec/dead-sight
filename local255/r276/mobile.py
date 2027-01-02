exec(open('optimize.py').read().split('exec(s+')[0])
pool=json.loads(Path('rank.json').read_text())
rows=[x for x in pool if x[0]!=0][:12]+[next(x for x in pool if x[0]==0)]
js=Path('optimize.js').read_text().replace('width=160,height=80','width=740,height=360').replace('C.aspect=2','C.aspect=740/360')
js=js.replace('for(let f=0;f<10;f++){','for(let f=0;f<10;f++){if(!'+json.dumps(list(set(r[9] for r in rows)))+'.includes(f)){samples.push(null,null,null,null);continue}')
js=js[:js.index('const frames')]+js[js.index('let seed=276'):].replace('[frames.length,hdr]','[samples.length,hdr]')
exec(s+"""
 print(run(js))
 final=sorted(run('return rank272('+json.dumps(rows)+')'),key=lambda r:r[1])
 Path('mobile.json').write_text(json.dumps(final))
 Path('best.json').write_text(json.dumps(final[0][3:14]))
 print(final[0][:10]);b.close()
""")
