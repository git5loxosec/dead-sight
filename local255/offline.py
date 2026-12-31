"""Empaqueta una revisión estática como HTML autocontenido para las pruebas."""
from pathlib import Path
from base64 import b64encode
import sys
root=Path(sys.argv[1] if len(sys.argv)>1 else 'r257')
dist=root/'dist'
html=(dist/'index.html').read_text().split('<script src="vendor.js"')[0]
vendor=(dist/'vendor.js').read_text()
game=(dist/'game.js').read_text()
for model in ('house.glb','operator.glb','rifle.glb'):
    assert game.count("'"+model+"'")==1
    game=game.replace("'"+model+"'", "'data:model/gltf-binary;base64,"+b64encode((dist/model).read_bytes()).decode()+"'")
out=root/'DEAD-SIGHT-0.5.html'
with out.open('x') as f:
    f.write(html+'<script>'+vendor+'</script><script>'+game+'</script></html>')
