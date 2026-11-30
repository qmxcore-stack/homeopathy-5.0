import re

with open('src/App.tsx', 'r') as f:
    content = f.read()

old_header = """<h2 className="text-5xl md:text-6xl lg:text-7xl font-serif font-bold text-[#143424] mb-6 leading-[1.05] tracking-tight flex flex-wrap items-baseline gap-x-4">
              <span className="text-[#C69024] italic text-6xl md:text-7xl lg:text-8xl">17</span>
              <span className="mt-2 md:mt-0">Modul Dalam<br className="hidden md:block"/> Satu Ebook</span>
            </h2>"""

new_header = """<h2 className="text-6xl md:text-7xl lg:text-8xl font-serif font-bold text-[#143424] mb-8 leading-[1.05] tracking-tight flex items-start gap-x-6">
              <div className="flex flex-col relative">
                <span className="text-[#C69024] italic text-7xl md:text-8xl lg:text-9xl leading-none">17</span>
                <div className="w-[120%] h-[2px] bg-[#C69024] absolute -bottom-4 -left-[10%]"></div>
              </div>
              <span className="mt-2 md:mt-4 leading-[1.1] text-5xl md:text-6xl lg:text-7xl">Modul Dalam<br/> Satu Ebook</span>
            </h2>"""

if old_header in content:
    new_content = content.replace(old_header, new_header)
    with open('src/App.tsx', 'w') as f:
        f.write(new_content)
    print("Fixed header")
else:
    print("Header not found")
