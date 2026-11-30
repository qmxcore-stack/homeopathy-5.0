import re
with open('src/App.tsx', 'r') as f:
    content = f.read()

pattern = r'<section id="pembayaran" className="py-16 md:py-24 bg-\[\#F7F9F7\] relative flex justify-center">'
replacement = r'<section id="pembayaran" className="pt-4 pb-16 md:pt-4 md:pb-24 bg-[#F7F9F7] relative flex justify-center -mt-8 md:-mt-12 z-20">'

if re.search(pattern, content):
    new_content = re.sub(pattern, replacement, content)
    with open('src/App.tsx', 'w') as f:
        f.write(new_content)
    print("Success Regex")
else:
    print("Pattern not found")
