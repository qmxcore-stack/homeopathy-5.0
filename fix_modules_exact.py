import re

with open('src/App.tsx', 'r') as f:
    content = f.read()

start_marker = "{/* 3. APA YANG ANDA AKAN PELAJARI (17 Modul) */}"
end_marker = "{/* 4. HIGHLIGHT BESAR - BUKAN SEKADAR EBOOK */}"

new_section = """{/* 3. APA YANG ANDA AKAN PELAJARI (17 Modul) */}
      <section className="py-16 md:py-24 bg-[#FAFAF7] relative overflow-hidden w-full">
        {/* Soft shadow/gradient at top right as seen in reference image */}
        <div className="absolute top-0 right-0 w-[400px] h-[400px] bg-black/5 rounded-full blur-[80px] pointer-events-none transform translate-x-1/3 -translate-y-1/3"></div>

        <div className="w-full max-w-4xl mx-auto px-5 sm:px-6 relative z-10">
          
          {/* Header Section */}
          <div className="mb-12 flex flex-col items-start w-full">
            <div className="flex items-center gap-3 md:gap-4 mb-6">
              <span className="text-[10px] md:text-xs font-medium tracking-[0.2em] uppercase text-gray-700">
                APA YANG ANDA AKAN PELAJARI
              </span>
              <div className="w-12 md:w-16 h-[1px] bg-[#C69024]"></div>
            </div>
            
            <h2 className="font-serif font-bold text-[#143424] mb-6 leading-[1.05] tracking-tight flex items-center gap-x-3 md:gap-x-5 w-full">
              <div className="flex flex-col relative shrink-0">
                <span className="text-[#C69024] italic text-7xl sm:text-8xl md:text-9xl leading-none pr-1">17</span>
                {/* Angled line */}
                <div className="w-[105%] h-[2px] bg-[#C69024] absolute -bottom-2 md:-bottom-3 -left-1 transform -rotate-3"></div>
              </div>
              <span className="leading-[1.1] text-4xl sm:text-5xl md:text-6xl lg:text-7xl pt-2">Modul Dalam<br/> Satu Ebook</span>
            </h2>
            
            <p className="text-gray-700 text-base md:text-xl max-w-md md:max-w-xl leading-relaxed">
              Panduan lengkap, langkah demi langkah<br className="hidden md:block"/> untuk amalan Homeopathy di rumah.
            </p>
          </div>
          
          {/* Modules List */}
          <div className="flex flex-col gap-5 md:gap-8 w-full">
            {modules.map((mod, index) => {
              const images = [
                "https://images.unsplash.com/photo-1608222351212-18fe0ec7b13b?q=80&w=500&auto=format&fit=crop",
                "https://images.unsplash.com/photo-1595133642398-e4b2d35272a2?q=80&w=500&auto=format&fit=crop",
                "https://images.unsplash.com/photo-1512069772995-ec65ed45afd6?q=80&w=500&auto=format&fit=crop",
                "https://images.unsplash.com/photo-1584308666744-24d5c474f2ae?q=80&w=500&auto=format&fit=crop"
              ];
              const imgSrc = images[index % images.length];

              return (
                <motion.div 
                  initial={{ opacity: 0, y: 20 }}
                  whileInView={{ opacity: 1, y: 0 }}
                  viewport={{ once: true, margin: "-50px" }}
                  transition={{ duration: 0.5 }}
                  key={mod.number} 
                  className="w-full bg-[#FCFCF9] rounded-[1.5rem] md:rounded-[2rem] p-5 sm:p-6 md:p-8 shadow-[0_8px_30px_rgba(0,0,0,0.03)] border border-[#EBEBEB] relative flex flex-row gap-4 sm:gap-6"
                >
                  {/* Text Section (Left) */}
                  <div className="flex flex-col w-[55%] sm:w-[60%] relative z-10">
                    <span className="text-[10px] md:text-xs font-medium tracking-[0.2em] uppercase text-gray-600 mb-1">MODUL</span>
                    <div className="text-5xl sm:text-6xl md:text-7xl font-serif font-bold text-[#C69024] mb-2 leading-none">
                      {mod.number}
                    </div>
                    <div className="w-8 md:w-10 h-[1.5px] bg-[#C69024] mb-4 md:mb-6"></div>
                    
                    <h3 className="text-xl sm:text-2xl md:text-3xl font-serif font-bold text-[#143424] mb-2 md:mb-3 leading-tight pr-2">{mod.title}</h3>
                    <p className="text-gray-700 leading-snug text-[13px] sm:text-sm md:text-base">
                      {mod.description}
                    </p>
                  </div>

                  {/* Image Section (Right) */}
                  <div className="w-[45%] sm:w-[40%] flex flex-col items-end justify-between relative z-10">
                     <div className="relative w-full aspect-square sm:aspect-[4/3] rounded-xl md:rounded-2xl overflow-hidden shadow-sm">
                        <img src={imgSrc} alt={mod.title} className="w-full h-full object-cover" loading="lazy" />
                     </div>
                     
                     {/* Arrow Button */}
                     <div className="w-9 h-9 sm:w-10 sm:h-10 md:w-12 md:h-12 rounded-full bg-[#F3E8D6] flex items-center justify-center shrink-0 mt-4 transition-transform hover:scale-105 cursor-pointer">
                       <ArrowRight className="w-4 h-4 sm:w-5 sm:h-5 text-[#8C6B1B]" strokeWidth={1.5} />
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
    print("Successfully exact matched modules section.")
else:
    print("Markers not found.")
