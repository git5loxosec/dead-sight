const fs=require('fs'),dir='node_modules/three/examples/jsm/'
const code=fs.readFileSync(dir+'loaders/KTX2Loader.js','utf8').replace('import {','const {').replace("} from 'three';","}=window.THREE;")
require('esbuild').buildSync({stdin:{contents:code+'\nwindow.DSKTX=KTX2Loader;',resolveDir:dir+'loaders'},bundle:true,format:'iife',outfile:'dist/ktx.js'})
for(const ext of ['js','wasm'])fs.copyFileSync(dir+'libs/basis/basis_transcoder.'+ext,'dist/basis_transcoder.'+ext)
fs.appendFileSync('dist/ktx.js','\n/*\n'+fs.readFileSync('node_modules/three/LICENSE','utf8')+'\n*/')
