import re

with open('src/App.tsx', 'r') as f:
    content = f.read()

start_marker = "{/* 1.5 PENGENALAN PENULIS */}"
end_marker = "{/* 2. PAIN POINT - NEW DESIGN */}"

new_section = """{/* 1.5 PENGENALAN PENULIS */}
      <section className="pb-8 md:pb-12 pt-4 md:pt-8 -mt-8 md:-mt-24 relative z-20 overflow-visible">
        {/* Subtle decorative background elements */}
        <div className="absolute top-0 right-0 w-96 h-96 bg-brand-green/5 rounded-bl-full pointer-events-none"></div>
        <div className="absolute bottom-0 left-0 w-64 h-64 bg-brand-gold/5 rounded-tr-full pointer-events-none"></div>
        
        <div className="max-w-4xl mx-auto px-4 sm:px-6 relative z-10">
          
          <motion.div 
            initial={{ opacity: 0, y: 30 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            transition={{ duration: 0.8 }}
            className="w-full bg-[#FAFAF7] shadow-xl relative pt-16 pb-20 px-6 md:px-16 flex flex-col items-center rounded-sm overflow-hidden"
          >
            {/* Top Area Wrapper (Absolute texts + Center Image) */}
            <div className="w-full relative flex justify-center mb-10 mt-6">
              
              {/* Top Left Text */}
              <div className="absolute left-0 top-0 hidden md:flex items-start">
                <div className="w-[1.5px] h-12 bg-gray-400 mr-4"></div>
                <div className="text-[11px] tracking-[0.2em] uppercase text-gray-800 font-medium leading-loose pt-1">
                  Kenali<br/>Penulis
                </div>
              </div>

              {/* Top Right Text */}
              <div className="absolute right-0 top-6 hidden md:flex flex-col items-start text-left">
                <div className="text-[10px] tracking-[0.2em] uppercase text-gray-700 font-medium leading-loose mb-3">
                  Ilmu<br/>Kesihatan<br/>Untuk<br/>Kehidupan<br/>Lebih Baik
                </div>
                <div className="w-8 h-[1px] bg-gray-400"></div>
              </div>

              {/* Middle Left Cursive Text */}
              <div className="absolute left-0 top-32 hidden lg:flex flex-col items-start transform -rotate-12">
                <div className="font-['Brush_Script_MT',cursive] font-serif text-3xl text-gray-800 leading-tight mb-4 opacity-80" style={{fontFamily: "'Playfair Display', serif", fontStyle: 'italic'}}>
                  Kesihatan<br/>Bermula Dengan<br/>Kesedaran
                </div>
                <div className="w-10 h-[1.5px] bg-gray-400"></div>
              </div>

              {/* Top Left Text (Mobile) */}
              <div className="flex md:hidden absolute left-0 -top-8 items-start">
                <div className="w-[1.5px] h-10 bg-gray-400 mr-3"></div>
                <div className="text-[9px] tracking-[0.2em] uppercase text-gray-800 font-medium leading-loose">
                  Kenali<br/>Penulis
                </div>
              </div>

              {/* Arched Image Container */}
              <div className="relative w-full max-w-[240px] z-20">
                <div className="aspect-[3/4] w-full rounded-t-full rounded-b-[2rem] overflow-hidden border-[6px] border-white shadow-md relative bg-[#DCE2DB]">
                  <img 
                    src="https://kitkecemasanhomeopathy.com/wp-content/uploads/2026/09/41761446_307478223363975_4409940289158905856_n.jpg" 
                    alt="Dr (H) Suraya binti Ariffin" 
                    className="w-full h-full object-cover"
                  />
                  
                  {/* Floating Logo Badge */}
                  <div className="absolute -bottom-1 -right-1 w-20 h-20 rounded-full border-4 border-white shadow-md overflow-hidden bg-white flex items-center justify-center z-20">
                    <img 
                      src="https://kitkecemasanhomeopathy.com/wp-content/uploads/2026/09/ChatGPT-Image-Sep-7-2026-06_28_53-PM.png"
                      alt="MPHM Logo"
                      className="w-full h-full object-contain p-1"
                    />
                  </div>
                </div>
              </div>
            </div>

            {/* Text Content */}
            <div className="text-center w-full max-w-3xl mx-auto flex flex-col items-center">
              
              <h2 className="text-3xl md:text-4xl lg:text-5xl font-serif font-bold text-[#143424] mb-1 leading-tight tracking-tight">
                Dr (H)
              </h2>
              <h1 className="text-4xl md:text-5xl lg:text-[4rem] font-serif font-bold text-[#143424] mb-6 leading-none tracking-tight">
                Suraya binti Ariffin
              </h1>

              <div className="w-full h-[1px] bg-gray-200 mb-6 max-w-lg"></div>

              <p className="text-[#4A5A52] font-semibold tracking-[0.15em] uppercase text-[9px] md:text-[11px] mb-8 leading-relaxed max-w-xl mx-auto">
                Humanitarian, Homeopathic & Naturopathic<br className="hidden md:block"/>
                Physician, Healthcare Awareness Activist
              </p>
              
              <div className="space-y-6 text-sm md:text-base text-gray-700 leading-relaxed mb-12 max-w-2xl font-medium">
                <p>
                  Dr (H) Suraya binti Ariffin merupakan seorang pengamal dalam bidang Homeopathy dan Naturopathy yang turut aktif dalam usaha meningkatkan kesedaran masyarakat terhadap penjagaan kesihatan.
                </p>
                <p>
                  Beliau telah mendapat sijil daripada <strong className="text-black">Majlis Perubatan Homeopathy Malaysia (MPHM) tahun 2010.</strong> Sejak itu, beliau telah menawar rawatan Homeopathy serta berkongsi ilmu dan panduan kesihatan secara berterusan.
                </p>
              </div>
              
              {/* Short Divider */}
              <div className="w-10 h-[2px] bg-gray-400 mb-10"></div>

              {/* 3 Icons Row */}
              <div className="grid grid-cols-3 gap-2 w-full max-w-2xl mb-12 items-start">
                {/* Item 1 */}
                <div className="flex flex-col items-center text-center px-2">
                  <div className="w-14 h-14 rounded-full bg-[#EAF0EB] flex items-center justify-center mb-4 border border-gray-200 shadow-sm">
                    <Leaf className="w-6 h-6 text-[#1A3626]" strokeWidth={1.5} />
                  </div>
                  <p className="text-[11px] md:text-xs text-gray-600 leading-snug">Pengamal<br/>Homeopathy &<br/>Naturopathy</p>
                </div>

                {/* Divider 1 */}
                <div className="relative flex justify-center h-full pt-4">
                  <div className="w-[1px] h-16 bg-gray-200 absolute top-2 left-0"></div>
                  <div className="flex flex-col items-center text-center px-2 w-full">
                    <div className="w-14 h-14 rounded-full bg-[#EAF0EB] flex items-center justify-center mb-4 border border-gray-200 shadow-sm">
                      <Users className="w-6 h-6 text-[#1A3626]" strokeWidth={1.5} />
                    </div>
                    <p className="text-[11px] md:text-xs text-gray-600 leading-snug">Aktif dalam<br/>kesedaran<br/>kesihatan</p>
                  </div>
                  <div className="w-[1px] h-16 bg-gray-200 absolute top-2 right-0"></div>
                </div>

                {/* Item 3 */}
                <div className="flex flex-col items-center text-center px-2">
                  <div className="w-14 h-14 rounded-full bg-[#EAF0EB] flex items-center justify-center mb-4 border border-gray-200 shadow-sm">
                    <Heart className="w-6 h-6 text-[#1A3626]" strokeWidth={1.5} />
                  </div>
                  <p className="text-[11px] md:text-xs text-gray-600 leading-snug">Komited untuk<br/>masyarakat lebih<br/>sihat</p>
                </div>
              </div>

              {/* Bottom Quote */}
              <div className="w-full flex items-center justify-center gap-6 mt-4">
                <div className="w-16 md:w-24 h-[1px] bg-gray-400"></div>
                <p className="font-serif italic text-2xl md:text-3xl text-[#143424] leading-snug text-center">
                  “Kesihatan hari ini,<br className="md:hidden"/> untuk kehidupan esok.”
                </p>
                <div className="w-16 md:w-24 h-[1px] bg-gray-400"></div>
              </div>

            </div>
          </motion.div>
        </div>
      </section>

      """

idx_start = content.find(start_marker)
idx_end = content.find(end_marker)

if idx_start != -1 and idx_end != -1:
    new_content = content[:idx_start] + new_section + content[idx_end:]
    with open('src/App.tsx', 'w') as f:
        f.write(new_content)
    print("Successfully replaced author section.")
else:
    print("Markers not found.")
