console.log('Main loaded')

async function searchCourses(q){
  const r = await fetch('/api/search?q=' + encodeURIComponent(q))
  return await r.json()
}

async function sendContact(data){
  await fetch('/api/contact', {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify(data)})
}
