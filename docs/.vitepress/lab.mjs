export function mountLab(host) {
  if (!host || host.childElementCount) return
  host.innerHTML = '<section style="margin:24px 0;padding:20px;border:1px solid #7c989a88;border-radius:10px;background:#53aea810">' +
    '<strong>改变实验条件</strong><p><label>长任务比例　<input id="share" type="range" min="0" max="100" value="40"> <output></output></label></p>' +
    '<p>其他三项平分剩余权重。推算总分 <b></b>，等权总分 74.65%。</p>' +
    '<hr><p><label>单次成功率　<input id="chance" type="range" min="0" max="100" value="20"> <output></output></label></p>' +
    '<p>每组八次独立尝试，出现正反例的概率为 <b></b>。</p></section>'
  const chart=document.createElement('div')
  const points=Array.from({length:101},(_,i)=>{
    const p=i/100
    return (24+3.8*i)+','+(110-96*(1-p**8-(1-p)**8))
  })
  chart.innerHTML='<svg viewBox="0 0 428 140" style="width:100%;max-width:640px;display:block" role="img" aria-label="横轴为单次成功率，纵轴为组内同时成功和失败的概率。两端低，中间高。">'+
    '<path d="M24 14H404 M24 62H404 M24 110H404" fill="none" stroke="currentColor" opacity=".16"/>'+
    '<polyline fill="none" stroke="#199b89" stroke-width="2.5" points="'+points.join(' ')+'"/>'+
    '<line y1="14" y2="110" stroke="currentColor" stroke-dasharray="3 4"/><circle r="4.5" fill="#df712e"/>'+
    '<g font-size="10" text-anchor="middle" fill="currentColor"><text x="24" y="127">0%</text><text x="214" y="127">50%</text><text x="404" y="127">100%</text></g></svg>'
  host.querySelector('section').append(chart)
  const [w,p] = host.querySelectorAll('input')
  const [first,second] = host.querySelectorAll('output')
  const [total,mix] = host.querySelectorAll('b')
  function update() {
    first.value = w.value + '%'
    second.value = p.value + '%'
    const x = w.valueAsNumber / 100, y = p.valueAsNumber / 100
    total.textContent = (x*51.2 + (1-x)*(86+95.4+66)/3).toFixed(2) + '%'
    const [cx,cy]=points[p.valueAsNumber].split(',')
    const marker=chart.querySelector('circle')
    marker.setAttribute('cx',cx)
    marker.setAttribute('cy',cy)
    for (const x of ['x1','x2']) chart.querySelector('line').setAttribute(x,cx)
    mix.textContent = ((1-y**8-(1-y)**8)*100).toFixed(2) + '%'
  }
  host.addEventListener('input',update)
  update()
}
