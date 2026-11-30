with open('src/App.tsx', 'r') as f:
    content = f.read()

target = """      {/* 1.5 PENGENALAN PENULIS */}

            {/* 8. FPX PAYMENT FORM */}
      <section id="pembayaran" className="py-16 md:py-24 bg-[#F7F9F7] relative flex justify-center">"""

replacement = """      {/* 1.5 PENGENALAN PENULIS */}

            {/* 8. FPX PAYMENT FORM */}
      <section id="pembayaran" className="pt-4 pb-16 md:pt-8 md:pb-24 bg-[#F7F9F7] relative flex justify-center -mt-12 md:-mt-20 z-20">"""

if target in content:
    content = content.replace(target, replacement)
    with open('src/App.tsx', 'w') as f:
        f.write(content)
    print("Success")
else:
    print("Target not found")
