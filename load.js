const canvasDS=document.createElement('canvas')
if(canvasDS.getContext('webgl2')){
 const script=document.createElement('script')
 script.src='game.js?v=257';document.body.append(script)
}else{
 document.body.classList.add('still')
 document.querySelector('#desc').textContent='Necesitas WebGL 2. Abre la prueba en Chrome o Edge con aceleración gráfica.'
 const button=document.querySelector('#start')
 button.textContent='REINTENTAR';button.disabled=false;button.onclick=()=>location.reload()
}