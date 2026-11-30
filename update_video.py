import re

with open('src/App.tsx', 'r') as f:
    content = f.read()

target_start = "{/* 3.5 BONUS VIDEO SECTION */}"
target_end = "      {/* 1.5 PENGENALAN PENULIS */}"

replacement = """      {/* 3.5 BONUS VIDEO SECTION */}
      <section className="py-12 md:py-20 bg-[#F7F9F7] relative flex justify-center">
        <div className="max-w-2xl w-full mx-auto px-5 sm:px-6 relative z-10">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            className="w-full bg-[#F5F7F2] rounded-[2rem] shadow-sm border border-gray-100 overflow-hidden relative flex flex-col"
          >
            {/* Top Image Section */}
            <div className="relative w-full aspect-[4/5] md:aspect-square flex-shrink-0">
              <img 
                src="https://kitkecemasanhomeopathy.com/wp-content/uploads/2026/09/3e5da786-3687-44ca-b4da-05932af0faaf-1.png" 
                alt="Video Penerangan" 
                className="w-full h-full object-cover rounded-t-[2rem]"
              />
              {/* Overlay for text readability (optional, subtle gradient) */}
              <div className="absolute inset-0 bg-gradient-to-b from-black/30 via-transparent to-black/20 rounded-t-[2rem]"></div>
              
              {/* Top Left Text */}
              <div className="absolute top-6 left-6 md:top-8 md:left-8 text-white">
                <p className="text-xs md:text-sm font-medium tracking-widest leading-relaxed">
                  VIDEO<br/>
                  PENERANGAN<br/>
                  EKSKLUSIF
                </p>
                <div className="w-8 h-[1px] bg-white/70 mt-3"></div>
              </div>

              {/* Center Play Button */}
              <div className="absolute inset-0 flex items-center justify-center pointer-events-none">
                <div className="w-20 h-20 md:w-24 md:h-24 bg-[#EBE7DF] rounded-full flex items-center justify-center shadow-lg pointer-events-auto cursor-pointer hover:scale-105 transition-transform">
                  {/* Custom SVG for play button triangle to match the sharp corner style */}
                  <svg width="24" height="28" viewBox="0 0 24 28" fill="none" xmlns="http://www.w3.org/2000/svg" className="ml-2">
                    <path d="M22.5 12.268C23.8333 13.0378 23.8333 14.9622 22.5 15.732L3.75 26.5574C2.41667 27.3272 0.75 26.365 0.75 24.8253L0.75 3.17468C0.75 1.635 2.41667 0.67279 3.75 1.44259L22.5 12.268Z" fill="#143424"/>
                  </svg>
                </div>
              </div>

              {/* Bottom Right Text */}
              <div className="absolute bottom-12 right-6 md:bottom-16 md:right-8 text-white/90 text-right flex flex-col items-end">
                <div className="w-[1px] h-10 md:h-12 bg-white/60 mb-3"></div>
                <p className="text-[9px] md:text-[10px] font-medium tracking-[0.2em] leading-relaxed">
                  ILMU<br/>
                  PENAWAR<br/>
                  UNTUK<br/>
                  KESIHATAN<br/>
                  LEBIH BAIK
                </p>
              </div>

              {/* Pill Badge (Absolute positioned to overlap image bottom edge) */}
              <div className="absolute -bottom-6 left-1/2 transform -translate-x-1/2 w-max max-w-[90%]">
                <div className="bg-[#E6EBE1] border border-[#D5DDD0] rounded-full px-5 py-3 md:px-6 md:py-3.5 flex items-center gap-4 shadow-sm">
                  <Gift className="w-5 h-5 text-[#143424]" strokeWidth={1.5} />
                  <div className="w-[1px] h-5 bg-[#C9D2C4]"></div>
                  <span className="text-[10px] md:text-xs font-bold tracking-[0.15em] uppercase text-[#143424]">
                    Istimewa Dalam Pakej Ini
                  </span>
                </div>
              </div>
            </div>

            {/* Bottom Text Section */}
            <div className="pt-16 pb-12 px-6 md:px-10 flex flex-col items-center text-center bg-[#F5F7F2]">
              <h3 className="text-4xl md:text-5xl font-serif text-gray-900 mb-6 leading-tight">
                30 Video Penerangan<br/>
                <span className="text-[#143424] italic">Eksklusif</span>
              </h3>
              
              <p className="text-gray-700 leading-relaxed text-sm md:text-base max-w-lg mb-10">
                Anda akan menerima 30 buah video penerangan eksklusif secara mendalam mengenai setiap jenis penawar yang disediakan. Setiap video ini dikendalikan dan diterangkan sendiri oleh <strong className="text-gray-900">Dr. (H) Suraya Ariffin</strong>, pakar yang berpengalaman, bagi memastikan anda benar-benar faham cara penggunaan serta manfaat setiap penawar secara optimum demi kesihatan yang lebih baik.
              </p>

              {/* Bottom Line */}
              <div className="w-48 h-[1px] bg-gray-300"></div>
            </div>

          </motion.div>
        </div>
      </section>

"""

idx_start = content.find(target_start)
idx_end = content.find(target_end)

if idx_start != -1 and idx_end != -1:
    new_content = content[:idx_start] + replacement + content[idx_end:]
    with open('src/App.tsx', 'w') as f:
        f.write(new_content)
    print("Section replaced.")
else:
    print("Could not find insertion point.", idx_start, idx_end)
