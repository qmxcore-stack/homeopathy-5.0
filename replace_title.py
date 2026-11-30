with open('src/App.tsx', 'r') as f:
    content = f.read()

target = """                  <div>
                    <p className="text-sm font-bold text-gray-900 leading-snug">Kit Kecemasan Homeopathy 5.0</p>
                    <p className="text-[11px] text-[#C69024] font-semibold mt-1 tracking-wider uppercase">Pakej Digital</p>
                  </div>"""

replacement = """                  <div>
                    <p className="text-sm font-bold text-gray-900 leading-snug">E-book Homeopathy 5.0 Beserta 30 Video Ekslusif Panduan Lengkap Homeopathy</p>
                    <p className="text-[11px] text-[#C69024] font-semibold mt-1 tracking-wider uppercase">Pakej Lengkap</p>
                  </div>"""

if target in content:
    content = content.replace(target, replacement)
    with open('src/App.tsx', 'w') as f:
        f.write(content)
    print("Replaced text successfully.")
else:
    print("Target not found.")
