const mapURL=new URL(location.href),selection=mapURL.searchParams.get('map')==='2'?'2':'1'
document.title='DEAD SIGHT • Residencia 0'+selection
document.getElementById('mapLabel').textContent='RESIDENCIA 0'+selection
for(const button of document.querySelectorAll('#maps button')){
 const id=button.dataset.map
 button.setAttribute('aria-pressed',String(id===selection))
 button.onclick=()=>{if(id!==selection){mapURL.searchParams.set('map',id);location.replace(mapURL.href)}}
}
const canvasDS=document.createElement('canvas')
if(canvasDS.getContext('webgl2')){
 const script=document.createElement('script')
 script.src='game.js?v=264';document.body.append(script)
}else{
 document.body.classList.add('still')
 document.querySelector('#desc').textContent='Necesitas WebGL 2. Abre la prueba en Chrome o Edge con aceleración gráfica.'
 const button=document.querySelector('#start')
 button.textContent='REINTENTAR';button.disabled=false;button.onclick=()=>location.reload()
}