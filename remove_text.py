import re

with open('src/App.tsx', 'r') as f:
    content = f.read()

# Remove Top Left Text
top_left_pattern = r'\{\/\* Top Left Text \*\/\}.*?<\/div>\s*<\/div>'
content = re.sub(top_left_pattern, '', content, flags=re.DOTALL)

# Let's do it with specific string replacement to be safer
to_remove_1 = """              {/* Top Left Text */}
              <div className="absolute top-6 left-6 md:top-8 md:left-8 text-white text-left">
                <p className="text-[10px] md:text-[11px] font-medium tracking-[0.2em] leading-relaxed">
                  VIDEO<br/>
                  PENERANGAN<br/>
                  EKSKLUSIF
                </p>
                <div className="w-8 h-[1px] bg-white/70 mt-3"></div>
              </div>"""

to_remove_2 = """              {/* Bottom Right Text */}
              <div className="absolute bottom-16 right-6 md:bottom-20 md:right-8 text-white/90 text-right flex flex-col items-end">
                <div className="w-[1px] h-10 md:h-12 bg-[#8C8C8C] mb-3"></div>
                <p className="text-[8px] md:text-[9px] text-[#4A4A4A] font-medium tracking-[0.2em] leading-relaxed">
                  ILMU<br/>
                  PENAWAR<br/>
                  UNTUK<br/>
                  KESIHATAN<br/>
                  LEBIH BAIK
                </p>
              </div>"""

if to_remove_1 in content:
    content = content.replace(to_remove_1, "")
else:
    print("to_remove_1 not found!")

if to_remove_2 in content:
    content = content.replace(to_remove_2, "")
else:
    print("to_remove_2 not found!")

with open('src/App.tsx', 'w') as f:
    f.write(content)

print("Text removed successfully.")
