"""Derive both SVG sprites and the browser installer from individual icon SVGs."""
from pathlib import Path
import html
import json
import re
import xml.etree.ElementTree as ET
root=Path(__file__).resolve().parents[1]
names=json.loads((root/'assets/icons/names.json').read_text())
symbols=[]
for name in names:
    if not re.fullmatch(r'[a-z][a-z0-9-]*',name):
        raise ValueError(f'Invalid icon name: {name}')
    source=(root/f'assets/icons/{name}.svg').read_text()
    element=ET.fromstring(source)
    attributes=' '.join(f'{key}="{html.escape(value,quote=True)}"' for key,value in element.attrib.items() if key not in ['width','height'])
    content=re.search(r'<svg\b[^>]*>(.*)</svg>',source,re.S).group(1)
    symbols.append(f'<symbol id="icon-{name}" {attributes}>{content}</symbol>')
body='\n'.join(symbols)+'\n'
inline='<svg xmlns="http://www.w3.org/2000/svg" aria-hidden="true" width="0" height="0" style="position:absolute;overflow:hidden">\n'+body+'</svg>\n'
(root/'assets/icons/symbols.html').write_text(inline)
(root/'assets/icons/sprite.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg">\n'+body+'</svg>\n')
(root/'scripts/icons.js').write_text('document.body.insertAdjacentHTML("afterbegin",'+json.dumps(inline)+');\nwindow.DS_ICON_NAMES = '+json.dumps(names)+';\n')
print(f'Generated sprites and icons.js from {len(names)} canonical icon SVGs')
