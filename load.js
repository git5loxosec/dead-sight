const mapURL=new URL(location.href)
if(mapURL.searchParams.has('map')){
 mapURL.searchParams.delete('map')
 history.replaceState(history.state,'',mapURL)
}
const canvasDS=document.createElement('canvas')
if(canvasDS.getContext('webgl2')){
 const script=document.createElement('script')
 script.src='game.js?v=278';document.body.append(script)
}else{
 document.body.classList.add('still')
 document.querySelector('#desc').textContent='Necesitas WebGL 2. Abre la prueba en Chrome o Edge con aceleración gráfica.'
 const button=document.querySelector('#start')
 button.textContent='REINTENTAR';button.disabled=false;button.onclick=()=>location.reload()
}