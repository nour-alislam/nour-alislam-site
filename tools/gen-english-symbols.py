import io, re

SYM = {}

SYM['e-cat'] = '''<symbol id="e-cat" viewBox="0 0 100 100">
<path d="M28 34l-2-20 18 10Z" fill="#F0A868"/><path d="M72 34l2-20-18 10Z" fill="#F0A868"/>
<path d="M32 30l-1-12 10 6Z" fill="#FFC9C9"/><path d="M68 30l1-12-10 6Z" fill="#FFC9C9"/>
<circle cx="50" cy="56" r="26" fill="#F0A868"/>
<ellipse cx="50" cy="66" rx="13" ry="10" fill="#FFE7D1"/>
<circle cx="40" cy="50" r="3.6" fill="#3B2A1A"/><circle cx="60" cy="50" r="3.6" fill="#3B2A1A"/>
<circle cx="41.2" cy="49" r="1.2" fill="#fff"/><circle cx="61.2" cy="49" r="1.2" fill="#fff"/>
<path d="M50 60l-4 4h8Z" fill="#E07A8A"/>
<path d="M50 64v3M50 67c-2 3-5 3-7 1M50 67c2 3 5 3 7 1" stroke="#B4652F" stroke-width="1.8" fill="none" stroke-linecap="round"/>
<path d="M22 56h10M22 62h10M68 56h10M68 62h10" stroke="#D98F5A" stroke-width="1.8" stroke-linecap="round"/>
</symbol>'''

SYM['e-dog'] = '''<symbol id="e-dog" viewBox="0 0 100 100">
<ellipse cx="24" cy="52" rx="9" ry="17" fill="#A9743F" transform="rotate(-12 24 52)"/>
<ellipse cx="76" cy="52" rx="9" ry="17" fill="#A9743F" transform="rotate(12 76 52)"/>
<circle cx="50" cy="52" r="26" fill="#C98A4B"/>
<ellipse cx="50" cy="64" rx="15" ry="12" fill="#F3DCC0"/>
<circle cx="40" cy="46" r="3.6" fill="#3B2A1A"/><circle cx="60" cy="46" r="3.6" fill="#3B2A1A"/>
<circle cx="41.2" cy="45" r="1.2" fill="#fff"/><circle cx="61.2" cy="45" r="1.2" fill="#fff"/>
<ellipse cx="50" cy="58" rx="5" ry="4" fill="#3B2A1A"/>
<path d="M50 62v4M50 66c-2 3-6 3-8 1M50 66c2 3 6 3 8 1" stroke="#8C5A2B" stroke-width="1.8" fill="none" stroke-linecap="round"/>
<path d="M50 70c-2 4-1 8 2 10 3-2 4-6 2-10Z" fill="#F08A8A"/>
</symbol>'''

SYM['e-egg'] = '''<symbol id="e-egg" viewBox="0 0 100 100">
<path d="M50 16c14 0 26 26 26 40 0 16-12 28-26 28S24 72 24 56c0-14 12-40 26-40Z" fill="#FFF6E8" stroke="#F0D9BC" stroke-width="3"/>
<ellipse cx="40" cy="46" rx="6" ry="10" fill="#FFFFFF" opacity=".9"/>
<circle cx="44" cy="66" r="3" fill="#F0D9BC"/><circle cx="58" cy="58" r="2.4" fill="#F0D9BC"/>
</symbol>'''

SYM['e-icecream'] = '''<symbol id="e-icecream" viewBox="0 0 100 100">
<path d="M38 52h24l-9 32c-1 4-5 4-6 0Z" fill="#E8B86B"/>
<path d="M40 56l8 20M48 56l-2 24" stroke="#C9954A" stroke-width="2" opacity=".7"/>
<circle cx="50" cy="40" r="16" fill="#FFC1D6"/>
<circle cx="36" cy="46" r="10" fill="#FFF0C9"/>
<circle cx="64" cy="46" r="10" fill="#A8E6C0"/>
<circle cx="50" cy="24" r="4" fill="#E4534A"/>
<circle cx="44" cy="36" r="2" fill="#FFFFFF" opacity=".8"/>
</symbol>'''

SYM['e-juice'] = '''<symbol id="e-juice" viewBox="0 0 100 100">
<path d="M32 30h36l-5 48c-1 4-4 6-8 6H45c-4 0-7-2-8-6Z" fill="#FFE0A3" stroke="#E8B86B" stroke-width="3"/>
<path d="M34 46h32l-3 32c-1 4-4 6-8 6H45c-4 0-7-2-8-6Z" fill="#FFA93C"/>
<rect x="56" y="12" width="6" height="26" rx="3" fill="#E4534A" transform="rotate(10 59 25)"/>
<ellipse cx="43" cy="58" rx="3" ry="5" fill="#FFFFFF" opacity=".5"/>
</symbol>'''

SYM['e-kite'] = '''<symbol id="e-kite" viewBox="0 0 100 100">
<path d="M50 12l26 30-26 30-26-30Z" fill="#6AA7FF"/>
<path d="M50 12v60M24 42h52" stroke="#FFFFFF" stroke-width="2.4" opacity=".8"/>
<path d="M50 72c0 8-8 8-8 16M42 88c-6-2-8 2-10 6" stroke="#8C6239" stroke-width="2.4" fill="none" stroke-linecap="round"/>
<path d="M50 72l-6 10 12 0Z" fill="#FF8FA3"/>
<path d="M30 88c4 4 8 4 12 0" stroke="#7BD88F" stroke-width="3" fill="none" stroke-linecap="round"/>
</symbol>'''

SYM['e-nest'] = '''<symbol id="e-nest" viewBox="0 0 100 100">
<path d="M18 54h64c0 16-14 26-32 26S18 70 18 54Z" fill="#C9954A"/>
<path d="M22 58h56M20 66h60" stroke="#A9743F" stroke-width="2.4" opacity=".7"/>
<circle cx="40" cy="52" r="8" fill="#FFF6E8" stroke="#F0D9BC" stroke-width="2"/>
<circle cx="58" cy="52" r="8" fill="#FFF6E8" stroke="#F0D9BC" stroke-width="2"/>
<circle cx="49" cy="46" r="8" fill="#FFF6E8" stroke="#F0D9BC" stroke-width="2"/>
<path d="M14 50c6-6 16-8 26-6M86 50c-6-6-16-8-26-6" stroke="#A9743F" stroke-width="3" fill="none" stroke-linecap="round"/>
</symbol>'''

SYM['e-orange'] = '''<symbol id="e-orange" viewBox="0 0 100 100">
<circle cx="50" cy="58" r="28" fill="#FF9F1C"/>
<circle cx="50" cy="58" r="28" fill="none" stroke="#E8860B" stroke-width="2.5" opacity=".6"/>
<path d="M50 30c0-8 6-14 15-15-1 10-7 15-15 15Z" fill="#4CC06B"/>
<circle cx="40" cy="48" r="6" fill="#FFC46B" opacity=".7"/>
<circle cx="58" cy="66" r="2.4" fill="#E8860B" opacity=".5"/><circle cx="44" cy="70" r="2.4" fill="#E8860B" opacity=".5"/>
</symbol>'''

SYM['e-pen'] = '''<symbol id="e-pen" viewBox="0 0 100 100">
<path d="M62 16l20 20-46 46-24 6 6-24Z" fill="#6AA7FF"/>
<path d="M62 16l20 20-6 6-20-20Z" fill="#3F7FE0"/>
<path d="M18 82l6-24 18 18Z" fill="#FFD84D"/>
<path d="M24 58l18 18" stroke="#E8B800" stroke-width="2" opacity=".7"/>
<path d="M46 34l20 20" stroke="#FFFFFF" stroke-width="2.4" opacity=".7"/>
</symbol>'''

SYM['e-queen'] = '''<symbol id="e-queen" viewBox="0 0 100 100">
<path d="M28 34l-4-16 12 8 8-12 6 14 8-14 8 12 12-8-4 16Z" fill="#FFC53D"/>
<circle cx="24" cy="18" r="3" fill="#FF8FA3"/><circle cx="76" cy="18" r="3" fill="#FF8FA3"/><circle cx="50" cy="12" r="3" fill="#6AA7FF"/>
<circle cx="50" cy="58" r="22" fill="#F7D2B4"/>
<path d="M28 50c0-10 10-18 22-18s22 8 22 18c-6-4-14-6-22-6s-16 2-22 6Z" fill="#8C5A2B"/>
<circle cx="42" cy="58" r="3.2" fill="#3B2A1A"/><circle cx="58" cy="58" r="3.2" fill="#3B2A1A"/>
<path d="M46 70c3 2 5 2 8 0" stroke="#C98A6A" stroke-width="2" fill="none" stroke-linecap="round"/>
<circle cx="34" cy="66" r="3" fill="#F7A8B8" opacity=".7"/><circle cx="66" cy="66" r="3" fill="#F7A8B8" opacity=".7"/>
<path d="M28 82h44c0 8-10 12-22 12s-22-4-22-12Z" fill="#C08BFF"/>
</symbol>'''

SYM['e-tree'] = '''<symbol id="e-tree" viewBox="0 0 100 100">
<rect x="45" y="62" width="10" height="26" rx="4" fill="#8C5A2B"/>
<circle cx="50" cy="42" r="24" fill="#4CC06B"/>
<circle cx="32" cy="54" r="15" fill="#5FD37E"/>
<circle cx="68" cy="54" r="15" fill="#3FAE5C"/>
<circle cx="50" cy="28" r="14" fill="#5FD37E"/>
<circle cx="40" cy="36" r="3" fill="#E4534A"/><circle cx="62" cy="44" r="3" fill="#E4534A"/><circle cx="52" cy="58" r="3" fill="#E4534A"/>
</symbol>'''

SYM['e-umbrella'] = '''<symbol id="e-umbrella" viewBox="0 0 100 100">
<path d="M50 18c20 0 34 14 36 32H14c2-18 16-32 36-32Z" fill="#6AA7FF"/>
<path d="M50 18c-8 0-14 14-14 32h28c0-18-6-32-14-32Z" fill="#FF8FA3"/>
<path d="M50 18v-4" stroke="#4A3728" stroke-width="3" stroke-linecap="round"/>
<path d="M50 50v26c0 6 4 10 9 10s9-4 9-9" stroke="#4A3728" stroke-width="4" fill="none" stroke-linecap="round"/>
</symbol>'''

SYM['e-van'] = '''<symbol id="e-van" viewBox="0 0 100 100">
<rect x="14" y="34" width="72" height="32" rx="8" fill="#FFC53D"/>
<rect x="52" y="40" width="26" height="16" rx="4" fill="#BFE3FF"/>
<rect x="22" y="40" width="22" height="16" rx="4" fill="#BFE3FF"/>
<circle cx="30" cy="70" r="9" fill="#3B2A1A"/><circle cx="30" cy="70" r="4" fill="#C9CED6"/>
<circle cx="70" cy="70" r="9" fill="#3B2A1A"/><circle cx="70" cy="70" r="4" fill="#C9CED6"/>
<circle cx="84" cy="46" r="3" fill="#FFF3A8"/>
</symbol>'''

SYM['e-water'] = '''<symbol id="e-water" viewBox="0 0 100 100">
<path d="M50 14c10 14 22 26 22 40 0 14-10 24-22 24S28 68 28 54c0-14 12-26 22-40Z" fill="#6EC1F0"/>
<path d="M50 30c-4 6-10 14-10 24 0 8 4 14 10 16" stroke="#BFE3FF" stroke-width="4" fill="none" stroke-linecap="round" opacity=".9"/>
<circle cx="58" cy="62" r="3" fill="#FFFFFF" opacity=".6"/>
</symbol>'''

SYM['e-xylophone'] = '''<symbol id="e-xylophone" viewBox="0 0 100 100">
<rect x="18" y="34" width="64" height="8" rx="4" fill="#FF8FA3"/>
<rect x="20" y="46" width="60" height="8" rx="4" fill="#FFC53D"/>
<rect x="24" y="58" width="52" height="8" rx="4" fill="#7BD88F"/>
<rect x="28" y="70" width="44" height="8" rx="4" fill="#6AA7FF"/>
<rect x="32" y="82" width="36" height="8" rx="4" fill="#C08BFF"/>
<circle cx="76" cy="22" r="6" fill="#E4534A"/><path d="M76 22l-14 20" stroke="#C9954A" stroke-width="3" stroke-linecap="round"/>
</symbol>'''

SYM['e-yoyo'] = '''<symbol id="e-yoyo" viewBox="0 0 100 100">
<path d="M50 8v26" stroke="#8C6239" stroke-width="3"/>
<circle cx="50" cy="58" r="26" fill="#FF8FA3"/>
<circle cx="50" cy="58" r="26" fill="none" stroke="#E4534A" stroke-width="3" opacity=".5"/>
<circle cx="50" cy="58" r="10" fill="#FFF6E8"/>
<circle cx="42" cy="48" r="6" fill="#FFFFFF" opacity=".55"/>
</symbol>'''

SYM['e-zebra'] = '''<symbol id="e-zebra" viewBox="0 0 100 100">
<ellipse cx="44" cy="54" rx="24" ry="15" fill="#F7F7FA"/>
<g stroke="#3B2A1A" stroke-width="5" stroke-linecap="round">
<path d="M28 45l-3 18M38 42l-3 24M48 42l-3 24M58 44l-3 20"/></g>
<path d="M60 46c6-8 12-12 18-13 4-1 6 2 6 6 0 7-4 12-9 15Z" fill="#F7F7FA"/>
<path d="M68 34c-1-6 1-10 4-13" stroke="#3B2A1A" stroke-width="4" fill="none" stroke-linecap="round"/>
<path d="M66 40c2-3 5-4 8-3" stroke="#3B2A1A" stroke-width="4" fill="none" stroke-linecap="round"/>
<ellipse cx="82" cy="30" rx="9" ry="6.5" fill="#F7F7FA" transform="rotate(-10 82 30)"/>
<path d="M76 24l-1-7 6 4Z" fill="#3B2A1A"/>
<circle cx="86" cy="28" r="2.2" fill="#3B2A1A"/>
<rect x="26" y="66" width="7" height="20" rx="3.5" fill="#F7F7FA" stroke="#E4E4EA" stroke-width="1.5"/>
<rect x="38" y="68" width="7" height="18" rx="3.5" fill="#F7F7FA" stroke="#E4E4EA" stroke-width="1.5"/>
<rect x="50" y="68" width="7" height="18" rx="3.5" fill="#F7F7FA" stroke="#E4E4EA" stroke-width="1.5"/>
<path d="M20 50c-5 4-6 10-4 14 2-5 5-8 8-10Z" fill="#3B2A1A"/>
</symbol>'''

s = io.open('index.html', encoding='utf-8').read()
for k in SYM:
    s = re.sub(r'<symbol id="%s".*?</symbol>' % k, '', s, flags=re.S)
block = "\n".join(SYM[k] for k in SYM)
k = s.find('<symbol id="p-apple"')
i = s.find('</svg>', s.rfind('<symbol id='))
assert i > 0 and k > 0
s = s[:i] + "\n" + block + s[i:]
io.open('index.html','w',encoding='utf-8').write(s)
print('inserted', len(SYM))
