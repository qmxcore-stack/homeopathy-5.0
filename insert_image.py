with open('src/App.tsx', 'r') as f:
    content = f.read()

target = """      </section>

      {/* 3. APA YANG ANDA AKAN PELAJARI (17 Modul) */}"""

replacement = """      </section>

      {/* 2. INFO GAMBAR */}
      <section className="w-full">
        <img 
          src="https://kitkecemasanhomeopathy.com/wp-content/uploads/2026/09/ChatGPT-Image-Sep-15-2026-10_25_50-PM.png" 
          alt="Info Lanjut Homeopathy" 
          className="w-full h-auto block mx-auto md:max-w-4xl"
        />
      </section>

      {/* 3. APA YANG ANDA AKAN PELAJARI (17 Modul) */}"""

if target in content:
    content = content.replace(target, replacement)
    with open('src/App.tsx', 'w') as f:
        f.write(content)
    print("Image section inserted successfully.")
else:
    print("Target not found.")
