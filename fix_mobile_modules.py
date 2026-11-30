import re

with open('src/App.tsx', 'r') as f:
    content = f.read()

start_marker = "{/* 3. APA YANG ANDA AKAN PELAJARI (17 Modul) */}"
end_marker = "{/* 4. HIGHLIGHT BESAR - BUKAN SEKADAR EBOOK */}"

new_section = """{/* 3. APA YANG ANDA AKAN PELAJARI (17 Modul) */}
      <section className="py-16 md:py-24 bg-[#FAFAF7] relative overflow-hidden w-full">
        <div className="w-full max-w-5xl mx-auto px-4 sm:px-6 relative z-10">
          
          {/* Header Section */}
          <div className="mb-12 md:mb-20 flex flex-col items-start w-full">
            <div className="flex items-center gap-3 md:gap-4 mb-4 md:mb-6">
              <span className="text-[9px] md:text-xs font-bold tracking-[0.2em] uppercase text-gray-800">
                APA YANG ANDA AKAN PELAJARI
              </span>
              <div className="w-8 md:w-12 h-[1px] bg-[#C69024]"></div>
            </div>
            
            <h2 className="text-4xl sm:text-5xl md:text-7xl lg:text-8xl font-serif font-bold text-[#143424] mb-6 md:mb-8 leading-[1.1] tracking-tight flex items-start gap-x-3 md:gap-x-6 w-full">
              <div className="flex flex-col relative shrink-0">
                <span className="text-[#C69024] italic text-5xl sm:text-6xl md:text-8xl lg:text-9xl leading-none">17</span>
                <div className="w-[120%] h-[2px] bg-[#C69024] absolute -bottom-2 md:-bottom-4 -left-[10%]"></div>
              </div>
              <span className="mt-1 md:mt-4 leading-[1.15] md:leading-[1.1] text-3xl sm:text-4xl md:text-6xl lg:text-7xl">Modul Dalam<br/> Satu Ebook</span>
            </h2>
            
            <p className="text-gray-700 text-sm sm:text-base md:text-xl max-w-lg leading-relaxed">
              Panduan lengkap, langkah demi langkah untuk amalan Homeopathy di rumah.
            </p>
          </div>
          
          {/* Modules List */}
          <div className="flex flex-col gap-6 w-full">
            {modules.map((mod, index) => {
              const isEven = index % 2 === 0;
              const images = [
                "https://images.unsplash.com/photo-1608222351212-18fe0ec7b13b?q=80&w=400&auto=format&fit=crop",
                "https://images.unsplash.com/photo-1595133642398-e4b2d35272a2?q=80&w=400&auto=format&fit=crop",
                "https://images.unsplash.com/photo-1512069772995-ec65ed45afd6?q=80&w=400&auto=format&fit=crop",
                "https://images.unsplash.com/photo-1584308666744-24d5c474f2ae?q=80&w=400&auto=format&fit=crop"
              ];
              const imgSrc = images[index % images.length];

              return (
                <motion.div 
                  initial={{ opacity: 0, y: 20 }}
                  whileInView={{ opacity: 1, y: 0 }}
                  viewport={{ once: true, margin: "-50px" }}
                  transition={{ duration: 0.5 }}
                  key={mod.number} 
                  className="w-full bg-[#F2F5F3] rounded-[1.5rem] md:rounded-[2rem] p-5 sm:p-8 md:p-12 flex flex-col md:flex-row items-center gap-6 md:gap-12 shadow-sm border border-black/5 relative overflow-hidden"
                >
                  
                  {/* Decorative Elements on Card */}
                  <div className="absolute top-4 right-4 md:top-8 md:right-8 w-1.5 h-1.5 md:w-2 md:h-2 rounded-full bg-[#C69024]/60"></div>
                  
                  {/* Text Section */}
                  <div className={`flex flex-col w-full relative z-10 ${!isEven ? 'md:order-2' : ''}`}>
                    <span className="text-[9px] md:text-xs font-bold tracking-[0.2em] uppercase text-gray-500 mb-1 md:mb-2">MODUL</span>
                    <div className="text-4xl md:text-6xl font-serif font-bold text-[#143424] mb-3 md:mb-6">
                      {mod.number}
                    </div>
                    <div className="w-8 md:w-10 h-[1.5px] bg-[#C69024]/70 mb-4 md:mb-8"></div>
                    <h3 className="text-xl sm:text-2xl md:text-3xl lg:text-4xl font-serif font-bold text-[#143424] mb-2 md:mb-4 leading-tight">{mod.title}</h3>
                    <p className="text-gray-700 leading-relaxed text-sm sm:text-base md:text-lg w-full max-w-full md:max-w-md">
                      {mod.description}
                    </p>
                  </div>

                  {/* Image Section (Arch) */}
                  <div className={`w-full flex justify-center relative z-10 mt-2 md:mt-0 md:w-[45%] lg:w-[40%] ${!isEven ? 'md:order-1' : ''}`}>
                     
                     {/* SVG Arc line decoration (Hidden on very small screens for cleaner look) */}
                     <svg className={`hidden md:block absolute top-0 w-full h-full text-[#C69024]/30 pointer-events-none ${isEven ? '-left-8' : '-right-8'}`} viewBox="0 0 100 100" preserveAspectRatio="none">
                        <path d={isEven ? "M100 0 A 100 100 0 0 0 0 100" : "M0 0 A 100 100 0 0 1 100 100"} fill="none" stroke="currentColor" strokeWidth="0.5"/>
                     </svg>

                     {/* Image Container constraints fixed for mobile 100% fit */}
                     <div className="relative w-full max-w-[200px] sm:max-w-[220px] md:max-w-[260px] aspect-[4/5] rounded-t-full rounded-b-[1.5rem] md:rounded-b-2xl overflow-hidden shadow-lg border-4 border-[#FAFAF7] mx-auto">
                        <div className="absolute inset-0 bg-black/5 z-10 mix-blend-overlay"></div>
                        <img src={imgSrc} alt={mod.title} className="w-full h-full object-cover" loading="lazy" />
                     </div>
                  </div>
                  
                </motion.div>
              );
            })}
          </div>

        </div>
      </section>
"""

idx_start = content.find(start_marker)
idx_end = content.find(end_marker)

if idx_start != -1 and idx_end != -1:
    new_content = content[:idx_start] + new_section + content[idx_end:]
    with open('src/App.tsx', 'w') as f:
        f.write(new_content)
    print("Successfully adjusted modules section for mobile.")
else:
    print("Markers not found.")
