import io, re

SYM = {}

SYM['l-duck'] = '''<symbol id="l-duck" viewBox="0 0 100 100">
<ellipse cx="48" cy="66" rx="30" ry="22" fill="#FFD84D"/>
<path d="M22 62c6-10 18-16 30-16 10 0 16 5 16 5l-8 12H24Z" fill="#FFC61E"/>
<circle cx="62" cy="34" r="18" fill="#FFE066"/>
<path d="M78 34c8 0 14 4 14 4s-6 5-14 4Z" fill="#F08A24"/>
<circle cx="66" cy="30" r="3.4" fill="#3B2A1A"/><circle cx="67.2" cy="29" r="1.2" fill="#fff"/>
<circle cx="55" cy="40" r="3" fill="#F7A8B8" opacity=".8"/>
<path d="M34 72c8 5 18 5 26 0" stroke="#E0A800" stroke-width="2.4" fill="none" stroke-linecap="round"/>
</symbol>'''

SYM['l-fox'] = '''<symbol id="l-fox" viewBox="0 0 100 100">
<path d="M26 20l4 24 14-12Z" fill="#F58A3C"/><path d="M74 20l-4 24-14-12Z" fill="#F58A3C"/>
<path d="M30 24l2 16 9-8Z" fill="#FFC08A"/><path d="M70 24l-2 16-9-8Z" fill="#FFC08A"/>
<circle cx="50" cy="56" r="28" fill="#F58A3C"/>
<path d="M50 84c-10 0-18-8-18-16 0-6 6-10 18-10s18 4 18 10c0 8-8 16-18 16Z" fill="#FFF1E3"/>
<circle cx="40" cy="50" r="3.6" fill="#3B2A1A"/><circle cx="60" cy="50" r="3.6" fill="#3B2A1A"/>
<circle cx="41.2" cy="49" r="1.2" fill="#fff"/><circle cx="61.2" cy="49" r="1.2" fill="#fff"/>
<path d="M50 62l-5 4h10Z" fill="#3B2A1A"/>
<path d="M50 68v4M50 72c-2 3-6 3-8 0M50 72c2 3 6 3 8 0" stroke="#C46A24" stroke-width="2" fill="none" stroke-linecap="round"/>
</symbol>'''

SYM['l-camel'] = '''<symbol id="l-camel" viewBox="0 0 100 100">
<ellipse cx="46" cy="62" rx="30" ry="18" fill="#D9A55F"/>
<circle cx="42" cy="48" r="14" fill="#E4B77A"/>
<path d="M70 60c6-6 10-14 12-24 1-4 6-4 6 1 0 12-4 22-8 28Z" fill="#D9A55F"/>
<ellipse cx="86" cy="32" rx="10" ry="8" fill="#E4B77A"/>
<circle cx="90" cy="30" r="2.6" fill="#3B2A1A"/>
<path d="M94 34h5" stroke="#B8863F" stroke-width="2.6" stroke-linecap="round"/>
<rect x="26" y="76" width="6" height="14" rx="3" fill="#C08F4E"/>
<rect x="42" y="76" width="6" height="14" rx="3" fill="#C08F4E"/>
<rect x="58" y="76" width="6" height="14" rx="3" fill="#C08F4E"/>
<path d="M22 60c-4 0-6-4-4-8" stroke="#C08F4E" stroke-width="3" fill="none" stroke-linecap="round"/>
</symbol>'''

SYM['l-horse'] = '''<symbol id="l-horse" viewBox="0 0 100 100">
<path d="M34 78c-4-16 0-30 10-38 8-7 18-8 24-4 6 4 6 12 2 16l-10 8c-2 8-2 12 2 18Z" fill="#B4763C"/>
<path d="M40 40c-6-4-6-14 2-18 6-3 12 0 12 6l-2 10Z" fill="#C98A4B"/>
<path d="M42 24c0-8 4-12 10-12l2 10Z" fill="#8C5A2B"/>
<circle cx="55" cy="40" r="3.4" fill="#3B2A1A"/><circle cx="56.2" cy="39" r="1.2" fill="#fff"/>
<path d="M62 52c4 1 6 4 6 8" stroke="#8C5A2B" stroke-width="3" fill="none" stroke-linecap="round"/>
<path d="M38 46c-2 10-2 22 0 30" stroke="#8C5A2B" stroke-width="3" fill="none" stroke-linecap="round"/>
</symbol>'''

SYM['l-sheep'] = '''<symbol id="l-sheep" viewBox="0 0 100 100">
<g fill="#FFF6EA"><circle cx="34" cy="52" r="14"/><circle cx="50" cy="42" r="16"/><circle cx="66" cy="52" r="14"/><circle cx="42" cy="66" r="14"/><circle cx="60" cy="66" r="14"/></g>
<ellipse cx="50" cy="58" rx="20" ry="22" fill="#F3D3B3"/>
<ellipse cx="28" cy="52" rx="7" ry="5" fill="#E8B98F"/><ellipse cx="72" cy="52" rx="7" ry="5" fill="#E8B98F"/>
<circle cx="43" cy="55" r="3.2" fill="#3B2A1A"/><circle cx="57" cy="55" r="3.2" fill="#3B2A1A"/>
<path d="M50 62l-4 3h8Z" fill="#D98F8F"/>
<path d="M44 70c4 3 8 3 12 0" stroke="#C98A6A" stroke-width="2" fill="none" stroke-linecap="round"/>
</symbol>'''

SYM['l-hen'] = '''<symbol id="l-hen" viewBox="0 0 100 100">
<ellipse cx="48" cy="64" rx="26" ry="22" fill="#FFF0DC"/>
<path d="M26 60c8-8 22-10 32-4 6 4 8 10 6 16-8 6-24 8-34 0Z" fill="#F6DCB8"/>
<circle cx="62" cy="38" r="16" fill="#FFF6E8"/>
<path d="M56 24c2-6 8-8 12-4 2-4 8-4 8 2 0 4-4 6-8 6Z" fill="#E4534A"/>
<path d="M76 38c7 0 12 3 12 3s-5 4-12 3Z" fill="#F5A623"/>
<circle cx="66" cy="35" r="3.2" fill="#3B2A1A"/><circle cx="67" cy="34" r="1.1" fill="#fff"/>
<circle cx="54" cy="44" r="3" fill="#F7A8B8" opacity=".8"/>
<path d="M36 78h4M50 80h4" stroke="#F5A623" stroke-width="4" stroke-linecap="round"/>
</symbol>'''

SYM['l-wolf'] = '''<symbol id="l-wolf" viewBox="0 0 100 100">
<path d="M28 22l2 22 13-10Z" fill="#9AA6B4"/><path d="M72 22l-2 22-13-10Z" fill="#9AA6B4"/>
<circle cx="50" cy="54" r="27" fill="#B8C0CC"/>
<path d="M50 82c-9 0-16-7-16-15 0-6 6-10 16-10s16 4 16 10c0 8-7 15-16 15Z" fill="#E8EDF3"/>
<circle cx="40" cy="48" r="3.6" fill="#2B3440"/><circle cx="60" cy="48" r="3.6" fill="#2B3440"/>
<circle cx="41.2" cy="47" r="1.2" fill="#fff"/><circle cx="61.2" cy="47" r="1.2" fill="#fff"/>
<path d="M50 60l-5 4h10Z" fill="#2B3440"/>
<path d="M42 70c3 2 5 2 8 0M58 70c-3 2-5 2-8 0" stroke="#8A95A3" stroke-width="2" fill="none" stroke-linecap="round"/>
</symbol>'''

SYM['l-pomegranate'] = '''<symbol id="l-pomegranate" viewBox="0 0 100 100">
<circle cx="50" cy="56" r="30" fill="#E0455A"/>
<path d="M50 26l-6-8 6 2 3-6 3 6 6-2-6 8Z" fill="#B5334A"/>
<path d="M50 26c0-8 6-14 14-14-2 9-7 14-14 14Z" fill="#4CC06B"/>
<ellipse cx="38" cy="46" rx="7" ry="10" fill="#FF8A9B" opacity=".6"/>
<circle cx="42" cy="62" r="3" fill="#FFD1D8" opacity=".5"/><circle cx="56" cy="68" r="3" fill="#FFD1D8" opacity=".5"/>
<circle cx="60" cy="54" r="3" fill="#FFD1D8" opacity=".5"/>
</symbol>'''

SYM['l-falcon'] = '''<symbol id="l-falcon" viewBox="0 0 100 100">
<circle cx="50" cy="52" r="27" fill="#8C6239"/>
<path d="M50 79c-10 0-18-6-18-14 0-6 8-10 18-10s18 4 18 10c0 8-8 14-18 14Z" fill="#D9B98A"/>
<path d="M50 62l-5 5h10Z" fill="#F5A623"/>
<path d="M50 66c-2 4-2 8 0 11 2-3 2-7 0-11Z" fill="#E08A1E"/>
<circle cx="39" cy="45" r="6" fill="#F5A623"/><circle cx="61" cy="45" r="6" fill="#F5A623"/>
<circle cx="39" cy="45" r="3" fill="#2B3440"/><circle cx="61" cy="45" r="3" fill="#2B3440"/>
<path d="M24 40c-6 2-10 8-10 14 6-2 10-6 12-10Z" fill="#6E4A28"/>
<path d="M76 40c6 2 10 8 10 14-6-2-10-6-12-10Z" fill="#6E4A28"/>
</symbol>'''

SYM['l-frog'] = '''<symbol id="l-frog" viewBox="0 0 100 100">
<circle cx="30" cy="36" r="13" fill="#6FD08C"/><circle cx="70" cy="36" r="13" fill="#6FD08C"/>
<circle cx="30" cy="36" r="7" fill="#fff"/><circle cx="70" cy="36" r="7" fill="#fff"/>
<circle cx="30" cy="36" r="3.6" fill="#2B3440"/><circle cx="70" cy="36" r="3.6" fill="#2B3440"/>
<ellipse cx="50" cy="62" rx="30" ry="24" fill="#7BD88F"/>
<path d="M50 54c-10 0-18 6-18 12 0 8 10 14 18 14s18-6 18-14c0-6-8-12-18-12Z" fill="#9FE3AC"/>
<path d="M38 72c4 5 20 5 24 0" stroke="#3E9B5B" stroke-width="2.6" fill="none" stroke-linecap="round"/>
<circle cx="24" cy="64" r="3.4" fill="#F7A8B8" opacity=".7"/><circle cx="76" cy="64" r="3.4" fill="#F7A8B8" opacity=".7"/>
</symbol>'''

SYM['l-peacock'] = '''<symbol id="l-peacock" viewBox="0 0 100 100">
<g opacity=".95"><circle cx="26" cy="44" r="10" fill="#4FBFD1"/><circle cx="74" cy="44" r="10" fill="#4FBFD1"/><circle cx="34" cy="24" r="10" fill="#6ED1A8"/><circle cx="66" cy="24" r="10" fill="#6ED1A8"/><circle cx="50" cy="16" r="10" fill="#8FD6F0"/></g>
<g><circle cx="26" cy="44" r="4" fill="#2C6E8F"/><circle cx="74" cy="44" r="4" fill="#2C6E8F"/><circle cx="34" cy="24" r="4" fill="#2C6E8F"/><circle cx="66" cy="24" r="4" fill="#2C6E8F"/><circle cx="50" cy="16" r="4" fill="#2C6E8F"/></g>
<ellipse cx="50" cy="66" rx="20" ry="22" fill="#2F8FB5"/>
<circle cx="50" cy="46" r="13" fill="#4FBFD1"/>
<circle cx="45" cy="44" r="2.8" fill="#123A4A"/><circle cx="55" cy="44" r="2.8" fill="#123A4A"/>
<path d="M50 52l-4 3h8Z" fill="#F5A623"/>
<path d="M50 55v6" stroke="#F5A623" stroke-width="2" stroke-linecap="round"/>
<path d="M40 84l-4 8M60 84l4 8" stroke="#F5A623" stroke-width="3" stroke-linecap="round"/>
</symbol>'''

SYM['l-envelope'] = '''<symbol id="l-envelope" viewBox="0 0 100 100">
<rect x="16" y="28" width="68" height="46" rx="7" fill="#FFF6E8" stroke="#E8C9A8" stroke-width="3"/>
<path d="M18 33l32 24 32-24" fill="none" stroke="#E8C9A8" stroke-width="3" stroke-linejoin="round"/>
<circle cx="50" cy="64" r="8" fill="#E0455A"/>
<path d="M50 60v8M46 64h8" stroke="#fff" stroke-width="2" stroke-linecap="round"/>
</symbol>'''

SYM['l-grapes'] = '''<symbol id="l-grapes" viewBox="0 0 100 100">
<path d="M50 24c0-8 6-14 14-16 0 10-6 16-14 16Z" fill="#4CC06B"/>
<path d="M50 24v8" stroke="#7A5230" stroke-width="3" stroke-linecap="round"/>
<g fill="#8B5CF6"><circle cx="40" cy="40" r="9"/><circle cx="58" cy="40" r="9"/><circle cx="32" cy="56" r="9"/><circle cx="50" cy="56" r="9"/><circle cx="68" cy="56" r="9"/><circle cx="42" cy="72" r="9"/><circle cx="60" cy="72" r="9"/><circle cx="50" cy="86" r="9"/></g>
<circle cx="37" cy="37" r="2.6" fill="#C4B5FD"/><circle cx="47" cy="53" r="2.6" fill="#C4B5FD"/><circle cx="57" cy="69" r="2.6" fill="#C4B5FD"/>
</symbol>'''

SYM['l-gazelle'] = '''<symbol id="l-gazelle" viewBox="0 0 100 100">
<path d="M40 22c-4-8-2-14 2-18M44 22c0-8 2-12 6-16" stroke="#8C6239" stroke-width="3" fill="none" stroke-linecap="round"/>
<path d="M60 22c4-8 2-14-2-18M56 22c0-8-2-12-6-16" stroke="#8C6239" stroke-width="3" fill="none" stroke-linecap="round"/>
<ellipse cx="50" cy="54" rx="24" ry="26" fill="#D9A05B"/>
<ellipse cx="28" cy="46" rx="9" ry="5" fill="#C98A4B" transform="rotate(-20 28 46)"/><ellipse cx="72" cy="46" rx="9" ry="5" fill="#C98A4B" transform="rotate(20 72 46)"/>
<ellipse cx="50" cy="66" rx="14" ry="13" fill="#F3D3B3"/>
<circle cx="40" cy="50" r="3.4" fill="#3B2A1A"/><circle cx="60" cy="50" r="3.4" fill="#3B2A1A"/>
<circle cx="41.2" cy="49" r="1.2" fill="#fff"/><circle cx="61.2" cy="49" r="1.2" fill="#fff"/>
<path d="M50 62l-4 4h8Z" fill="#8C5A2B"/>
<path d="M44 74c4 3 8 3 12 0" stroke="#C98A6A" stroke-width="2" fill="none" stroke-linecap="round"/>
</symbol>'''

SYM['l-elephant'] = '''<symbol id="l-elephant" viewBox="0 0 100 100">
<circle cx="28" cy="52" r="20" fill="#9AA6B4"/><circle cx="72" cy="52" r="20" fill="#9AA6B4"/>
<circle cx="28" cy="52" r="13" fill="#C6D0DB"/><circle cx="72" cy="52" r="13" fill="#C6D0DB"/>
<circle cx="50" cy="50" r="26" fill="#A9B4C4"/>
<path d="M50 66c-6 0-9 6-9 12 0 6 3 10 9 10s9-4 9-10c0-6-3-12-9-12Z" fill="#A9B4C4"/>
<path d="M43 86c-3 2-6 1-7-2" stroke="#8A95A3" stroke-width="2.4" fill="none" stroke-linecap="round"/>
<circle cx="40" cy="44" r="3.4" fill="#2B3440"/><circle cx="60" cy="44" r="3.4" fill="#2B3440"/>
<circle cx="41.2" cy="43" r="1.2" fill="#fff"/><circle cx="61.2" cy="43" r="1.2" fill="#fff"/>
</symbol>'''

SYM['l-lemon'] = '''<symbol id="l-lemon" viewBox="0 0 100 100">
<path d="M50 20c14 0 26 12 26 26 0 16-12 28-26 28S24 62 24 46c0-14 12-26 26-26Z" fill="#FFD84D"/>
<path d="M50 16l-4-6 4 2 4-2-4 6Z" fill="#E0B800"/>
<path d="M50 74l-4 8 4-2 4 2-4-8Z" fill="#E0B800"/>
<path d="M50 20c-8 0-16 8-18 18" stroke="#FFF1A8" stroke-width="4" fill="none" stroke-linecap="round" opacity=".8"/>
<path d="M40 52c6 4 14 4 20 0" stroke="#E0B800" stroke-width="2.4" fill="none" stroke-linecap="round" opacity=".6"/>
</symbol>'''

SYM['l-banana'] = '''<symbol id="l-banana" viewBox="0 0 100 100">
<path d="M22 34c2 26 20 44 46 46 8 1 12-4 10-10-2-5-8-6-14-8-14-5-24-16-28-30-1-5-6-6-10-4-3 1-4 4-4 6Z" fill="#FFD84D"/>
<path d="M26 36c4 22 20 38 42 40" stroke="#E8B800" stroke-width="3" fill="none" stroke-linecap="round" opacity=".7"/>
<path d="M78 80c4 0 6-4 4-8-1-3-4-4-6-4Z" fill="#C9A227"/>
<path d="M22 34c-4-2-6-6-4-10 3 2 6 6 6 8Z" fill="#7A5230"/>
</symbol>'''

SYM['l-bee'] = '''<symbol id="l-bee" viewBox="0 0 100 100">
<ellipse cx="36" cy="36" rx="14" ry="9" fill="#DFF3FF" opacity=".95" transform="rotate(-25 36 36)"/>
<ellipse cx="64" cy="36" rx="14" ry="9" fill="#DFF3FF" opacity=".95" transform="rotate(25 64 36)"/>
<ellipse cx="50" cy="58" rx="26" ry="20" fill="#FFC61E"/>
<path d="M38 40c-4 12-4 24 0 36M50 38c-3 13-3 27 0 40M62 40c4 12 4 24 0 36" stroke="#3B2A1A" stroke-width="6" fill="none" stroke-linecap="round"/>
<circle cx="50" cy="34" r="13" fill="#FFD84D"/>
<circle cx="45" cy="32" r="3" fill="#3B2A1A"/><circle cx="55" cy="32" r="3" fill="#3B2A1A"/>
<path d="M46 20l-3-8M54 20l3-8" stroke="#3B2A1A" stroke-width="2.4" stroke-linecap="round"/>
<path d="M48 40c1 2 3 2 4 0" stroke="#3B2A1A" stroke-width="2" fill="none" stroke-linecap="round"/>
</symbol>'''

SYM['l-hoopoe'] = '''<symbol id="l-hoopoe" viewBox="0 0 100 100">
<ellipse cx="48" cy="66" rx="26" ry="20" fill="#E8A87C"/>
<path d="M32 62c8-6 20-8 30-4 6 3 8 8 6 12-10 6-24 6-34-2Z" fill="#F3C6A5"/>
<circle cx="62" cy="42" r="16" fill="#F0B98D"/>
<path d="M50 30c-2-10 2-18 8-20 0 8 2 12 6 14-4 2-8 4-14 6Z" fill="#E8A87C"/>
<path d="M56 26c0-8 4-14 10-16 0 8-4 14-10 16Z" fill="#3B2A1A" opacity=".8"/>
<path d="M76 42c10 0 16 3 16 3s-6 5-16 3Z" fill="#4A3728"/>
<circle cx="66" cy="39" r="3.2" fill="#3B2A1A"/><circle cx="67" cy="38" r="1.1" fill="#fff"/>
<path d="M34 80l-3 8M52 84v6" stroke="#C97A4A" stroke-width="3" stroke-linecap="round"/>
</symbol>'''

SYM['l-hand'] = '''<symbol id="l-hand" viewBox="0 0 100 100">
<rect x="34" y="34" width="10" height="30" rx="5" fill="#F3C6A5"/>
<rect x="45" y="26" width="10" height="38" rx="5" fill="#F7D2B4"/>
<rect x="56" y="30" width="10" height="34" rx="5" fill="#F3C6A5"/>
<rect x="67" y="40" width="9" height="24" rx="4.5" fill="#EFBE9B"/>
<path d="M34 62h34v10c0 12-8 20-18 20s-18-8-18-20Z" fill="#F7D2B4"/>
<path d="M30 52c-5 0-8 5-6 10l6 10c2 3 6 2 6-2V56c0-2-2-4-6-4Z" fill="#EFBE9B"/>
<path d="M44 76c4 3 12 3 16 0" stroke="#D9A177" stroke-width="2" fill="none" stroke-linecap="round" opacity=".7"/>
</symbol>'''

s = io.open('index.html', encoding='utf-8').read()
# strip any previous version of these symbols
for k in SYM:
    s = re.sub(r'<symbol id="%s".*?</symbol>' % k, '', s, flags=re.S)
block = "\n".join(SYM[k] for k in SYM)
i = s.find('</svg>', s.find('<symbol id="p-apple"'))
assert i > 0
s = s[:i] + block + "\n" + s[i:]
io.open('index.html','w',encoding='utf-8').write(s)
print('inserted', len(SYM), 'symbols at', i)
