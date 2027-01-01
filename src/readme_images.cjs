// Publish the viewer and a curated gallery. The README features a subset.
// Never copy the entire previews directory or accept an arbitrary path from Markdown.
const fs = require('node:fs')
const path = require('node:path')
const {createHash} = require('node:crypto')
const assert = require('node:assert/strict')

const root = path.resolve(__dirname, '..')
const readme = path.join(root, 'README.md')
const gallery = path.join(root,'docs','校园图集.md')
const site = 'https://nu0txer.github.io/stjz/'
const cover = 'previews/cover.jpg'
const two = n => String(n).padStart(2, '0')
const after = (section, ids) => ids.map(id => section+'/after-'+two(id)+'.webp')
const approved = new Set([
  'desktop.png', 'buildings.jpg', 'inscription.webp',
  ...after('gym', [1,2,3]), 'court-mural.webp',
  ...[0,1,2,3].map(i=>'light-'+i+'.webp'),
  'exercise/08.webp', 'exercise/09.webp',
  'exercise/third-hill.webp', 'exercise/third-court.webp',
  ...after('track', [1,2,3,4,5,6,7,8,9]),
  ...after('grade', [1,2,3,4,5,6]),
  ...after('coast', [1,2,3,9]),
  ...[3,12,14,17,19,25,26,27,30,31,32,35,36,37,38,39,40,41,42,43,44,45].map(n => two(n)+'.webp'),
  ...[6,7,33,34].map(n => 'tour-'+two(n)+'.jpg')
].map(name => 'previews/'+name))

function bytes(file) {
  const source = path.join(root, file)
  assert.equal(fs.realpathSync(source), source, 'Refusing a symlink: '+file)
  const data = fs.readFileSync(source)
  assert(data.length > 0, file)
  return data
}

function assetUrl(file) {
  const version = createHash('sha256').update(bytes(file)).digest('hex').slice(0,12)
  return site+file+'?v='+version
}

// Sharing clients read the initial HTML without starting the WebGL viewer.
function socialTags(isGallery = false) {
  const title = isGallery ? '校园图集 · 海关顶41号' : '海关顶41号 · 汕头市金山中学三维校园漫游'
  const description = isGallery
    ? '从校门到观海平台，浏览汕头市金山中学礐石校园的三维全景与建筑近景。'
    : '沿校门宽阶上山，穿过三教前的篮球场，走到观海平台看内海湾。在三维校园里，重走汕头市金山中学的山路。'
  const image = assetUrl(cover)
  const alt = '海关顶41号 · 汕头市金山中学三维校园漫游，山林间的教学楼、西校区与田径场全景'
  return `<meta name="description" content="${description}">
<meta property="og:type" content="website">
<meta property="og:locale" content="zh_CN">
<meta property="og:site_name" content="海关顶41号">
<meta property="og:url" content="${site}${isGallery ? 'previews/' : ''}">
<meta property="og:title" content="${title}">
<meta property="og:description" content="${description}">
<meta property="og:image" content="${image}">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1280">
<meta property="og:image:height" content="640">
<meta property="og:image:alt" content="${alt}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="${title}">
<meta name="twitter:description" content="${description}">
<meta name="twitter:image" content="${image}">
<meta name="twitter:image:alt" content="${alt}">`
}

function catalogue(markdown, full = false) {
  const items = new Map()
  for (const [, caption, src] of markdown.matchAll(/!\[([^\]\n]+)\]\(([^)\n]+)\)/g)) {
    const file = src.replace(/^\.\.\/previews\//,'previews/').replace(/^https:\/\/nu0txer\.github\.io\/stjz\//,'').split('?')[0]
    assert(approved.has(file) || (!full && file === cover), 'Unapproved README image: '+file)
    assert(!items.has(file), 'Duplicate README image: '+file)
    items.set(file, {file, caption, src, url:assetUrl(file)})
  }
  if (full) assert.deepEqual(new Set(items.keys()), approved, 'Missing gallery screenshots')
  else assert.ok(items.size>0, 'README has no images')
  return Array.from(items.values())
}

function fullGallery() {
  return catalogue(fs.readFileSync(gallery,'utf8'), true)
}

function rewrite(markdown, items, local) {
  for (const {src, file, url} of items) {
    markdown = markdown.replace(']('+src+')', ']('+(local ? file : url)+')')
  }
  return local ? markdown.replaceAll(']('+site+'#v3/','](dist/index.html#v3/')
    .replaceAll(']('+site+')','](dist/index.html)')
    .replaceAll(']('+site+'previews/)','](docs/校园图集.md)') : markdown
}

function stage(target, items) {
  // A fresh directory prevents stale or private files from entering the artifact.
  fs.mkdirSync(target)
  for (const name of ['index.html','sw.js']) {
    fs.writeFileSync(path.join(target,name), bytes('dist/'+name))
  }
  for (const {file} of [{file:cover}, ...items]) {
    const out = path.join(target,file)
    fs.mkdirSync(path.dirname(out), {recursive:true})
    fs.writeFileSync(out, bytes(file))
  }
  const escape = text => text.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;')
  const cards = items.map(({url, caption}, i) => {
    const src = url.slice((site+'previews/').length)
    const alt = escape(caption)
    return '<figure><a href="'+src+'"><img src="'+src+'" alt="'+alt+'" '+(i ? 'loading="lazy"' : 'fetchpriority="high"')+'></a>'+
      '<figcaption><span>'+two(i+1)+'</span>'+alt+'</figcaption></figure>'
  })
  const template = fs.readFileSync(path.join(__dirname,'readme_gallery.html'),'utf8')
  fs.writeFileSync(path.join(target,'previews/index.html'),template
    .replace('<!--SOCIAL-->',socialTags(true)).replace('<!--CARDS-->',()=>cards.join('\n')))
  console.log('Pages artifact: viewer, cover, screenshot index and '+items.length+' approved images')
}

if (require.main === module && process.argv[2] === '--social') {
  process.stdout.write(socialTags())
} else if (require.main === module) {
  const original = fs.readFileSync(readme,'utf8')
  const items = catalogue(original)
  switch (process.argv[2]) {
    case '--stage': stage(process.argv[3], fullGallery()); break
    case '--update': fs.writeFileSync(readme, rewrite(original,items,false)); break
    case '--offline': process.stdout.write(rewrite(original,items,true)); break
    default: throw new Error('Usage: node src/readme_images.cjs --stage NEW_DIRECTORY | --update | --offline | --social')
  }
}
module.exports = {catalogue, rewrite, fullGallery, cover}
