"""Dependency-free structural, token, contrast and package checks."""
from pathlib import Path
from html.parser import HTMLParser
import json,re,xml.etree.ElementTree as ET,hashlib,sys
root=Path(__file__).resolve().parents[1]
errors=[]
def check(ok,msg):
 if not ok: errors.append(msg)
data=json.loads((root/'tokens/design-tokens.json').read_text())
def resolve(value,theme='light'):
 if value.startswith('{'):
  group,key=value[1:-1].split('.')
  return resolve(data[group][key],theme)
 return value
def color(name,theme):return resolve(data['themes'][theme].get(name,data['semantic'].get(name,'')),theme)
def lum(h):
 rgb=[int(h[i:i+2],16)/255 for i in [1,3,5]]
 linear=[v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4 for v in rgb]
 return sum(a*b for a,b in zip(linear,[.2126,.7152,.0722]))
def contrast(a,b):
 l=sorted([lum(a),lum(b)]);return (l[1]+.05)/(l[0]+.05)
pairs=[('text','surface',4.5),('text-muted','surface',4.5),('text-muted','canvas',4.5),('action','surface',4.5),('action','selected',4.5),('on-action','action',4.5),('on-action','action-hover',4.5),('on-action','action-active',4.5),('success','success-bg',4.5),('warning','warning-bg',4.5),('danger','danger-bg',4.5),('info','info-bg',4.5),('border-control','surface',3),('focus','surface',3),('focus','canvas',3),('chart-1','surface',3),('chart-2','surface',3)]
report=[]
for theme in ['light','dark']:
 for fg,bg,minratio in pairs:
  ratio=contrast(color(fg,theme),color(bg,theme))
  report.append(dict(theme=theme,foreground=fg,background=bg,ratio=round(ratio,3),minimum=minratio,pass_=ratio>=minratio))
  check(ratio>=minratio,f'Contrast: {theme} {fg}/{bg} is {ratio:.3f}, needs {minratio}')
(root/'docs/contrast-report.json').write_text(json.dumps({'method':'sRGB relative luminance contrast, WCAG formula','pairs':report,'sourceBlueWhiteRatio':contrast('#5569FE','#FFFFFF')},indent=2)+'\n')
registry=json.loads((root/'components/component-registry.json').read_text())
check(len(registry)==62,'Expected 62 component contracts')
for c in registry:
 for key in ['purpose','anatomy','variants','states','tokens','dimensions','responsive','keyboard','do','dont','implementation']:check(bool(c.get(key)),f'{c["id"]}: missing {key}')
 check((root/c['implementation']).is_file(),f'Missing standalone: {c["id"]}')
 for token in c['tokens'].split(', '):check(token in data['semantic'] or token in data['scale'],f'{c["id"]}: missing token {token}')
manifest=json.loads((root/'assets/asset-manifest.json').read_text())
for asset in manifest['assets']:check((root/asset['path']).exists(),f'Missing asset {asset["path"]}')
assetpaths={a['path'] for a in manifest['assets']}
actual={str(p.relative_to(root)) for p in (root/'assets').rglob('*') if p.is_file() and p.name!='.DS_Store'}
check(actual==assetpaths,f'Asset manifest mismatch: {actual.symmetric_difference(assetpaths)}')
for f in (root/'assets').rglob('*.svg'):
 try:ET.parse(f)
 except ET.ParseError as e:errors.append(f'Invalid SVG {f}: {e}')
release=json.loads((root/'design-system.json').read_text())
check(bool(re.fullmatch(r'(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)',release['version'])),'Release version must be MAJOR.MINOR.PATCH')
package=json.loads((root/'package.json').read_text())
check(package['version']==release['version'],'npm package version differs from design-system.json')
check(package['name']=='@diaamagdi/evercare-admin-design-system','Unexpected npm package name')
check(package['publishConfig']['registry']=='https://npm.pkg.github.com','npm package registry must be GitHub Packages')
for export in ('./styles.css','./tokens.css','./tokens.json','./design-system.json'):
 check((root/package['exports'][export]).is_file(),f'Missing npm export {export}')
for directory in ('styles/','tokens/','scripts/','assets/'):
 check(directory in package['files'],f'Missing npm runtime directory {directory}')
for path,expected in release['provenance']['logos'].items():
 check(hashlib.sha256((root/path).read_bytes()).hexdigest()==expected,f'Logo provenance mismatch: {path}')
for key,path in release['entrypoints'].items():
 check((root/path).is_file(),f'Missing repository entry point {key}: {path}')
for path in release['runtime']['javascriptOrder']:
 check((root/path).is_file(),f'Missing runtime dependency {path}')
check('"version":"'+release['version']+'"' in (root/'scripts/version.js').read_text(),'Generated browser version is stale')
for name in ['AGENTS.md','CONTRIBUTING.md','CHANGELOG.md','LICENSE.md','package.json','.gitignore','.github/workflows/validate.yml','docs/consuming.md','docs/versioning.md','docs/distribution.md']:
 check((root/name).is_file(),f'Missing repository handoff file: {name}')
class Links(HTMLParser):
 def __init__(self,path):super().__init__();self.path=path
 def handle_starttag(self,tag,attrs):
  for key,value in attrs:
   if key not in ['src','href'] or not value or value.startswith(('#','http:','https:','data:','mailto:')):continue
   target=(self.path.parent/value.split('#')[0].split('?')[0]).resolve()
   check(target.is_relative_to(root),f'HTML path escapes repository: {value}')
   check(target.exists(),f'Broken {key} {value} in {self.path.relative_to(root)}')
for f in root.rglob('*.html'):
 if 'dist' not in f.relative_to(root).parts: Links(f).feed(f.read_text())
for cssfile in (root/'styles').glob('*.css'):
 for relative in re.findall(r'@import url\([\"\']([^\"\']+)[\"\']\)',cssfile.read_text()):
  check((cssfile.parent/relative).resolve().is_file(),f'Broken CSS import: {relative}')
css='\n'.join(p.read_text() for p in (root/'styles').glob('*.css'))
known=set(data['semantic'])|set(data['scale'])|{'primitive-'+k for k in data['primitive']}
for token in set(re.findall(r'var\(--([\w-]+)',css)):check(token in known,f'Undefined CSS variable: {token}')
for f in (root/'scripts').glob('*.js'):
 check(not re.search(r'https?://[^\s"\']+\.(?:js|css|woff2?|otf|png|jpg)',f.read_text()),f'External runtime asset in {f}')
print(json.dumps({'components':len(registry),'assets':len(actual),'htmlFiles':len(list(root.rglob('*.html'))),'contrastPairs':len(report),'errors':errors},indent=2))
sys.exit(bool(errors))
