import re

with open('src/App.tsx', 'r') as f:
    content = f.read()

target = """          {/* Modules List */}
          <div className="flex flex-col gap-5 md:gap-8 w-full">
            {modules.map((mod, index) => {
              // Read from data.ts or fallback to a placeholder if undefined
              const imgSrc = (mod as any).image || "https://images.unsplash.com/photo-1608222351212-18fe0ec7b13b?q=80&w=500&auto=format&fit=crop";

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
          </div>"""

replacement = """          {/* Modules List - Accordion Minimalism */}
          <div className="flex flex-col gap-3 md:gap-4 w-full">
            {modules.map((mod, index) => {
              const imgSrc = (mod as any).image;
              const isExpanded = expandedModule === mod.number;
              return (
                <motion.div 
                  initial={{ opacity: 0, y: 10 }}
                  whileInView={{ opacity: 1, y: 0 }}
                  viewport={{ once: true }}
                  transition={{ duration: 0.3 }}
                  key={mod.number} 
                  className={`w-full rounded-2xl md:rounded-[1.5rem] border transition-colors duration-300 overflow-hidden ${isExpanded ? 'bg-white border-[#C69024] shadow-sm' : 'bg-[#FCFCF9] border-[#EBEBEB] hover:border-gray-300'}`}
                >
                  {/* Accordion Header */}
                  <button
                    onClick={() => setExpandedModule(isExpanded ? null : mod.number)}
                    className="w-full text-left px-5 py-4 md:px-6 md:py-5 flex items-center justify-between focus:outline-none"
                  >
                    <div className="flex items-center gap-4">
                      <div className={`font-serif font-bold text-2xl md:text-3xl transition-colors duration-300 ${isExpanded ? 'text-[#C69024]' : 'text-gray-400'}`}>
                        {mod.number}
                      </div>
                      <h3 className={`font-serif font-bold text-lg md:text-xl transition-colors duration-300 ${isExpanded ? 'text-[#143424]' : 'text-gray-700'}`}>
                        {mod.title}
                      </h3>
                    </div>
                    <div className={`w-8 h-8 rounded-full flex items-center justify-center shrink-0 transition-transform duration-300 ${isExpanded ? 'bg-[#F3E8D6] rotate-180' : 'bg-gray-100'}`}>
                       <ChevronDown className={`w-4 h-4 ${isExpanded ? 'text-[#8C6B1B]' : 'text-gray-500'}`} strokeWidth={2} />
                    </div>
                  </button>

                  {/* Accordion Content */}
                  <AnimatePresence>
                    {isExpanded && (
                      <motion.div
                        initial={{ height: 0, opacity: 0 }}
                        animate={{ height: 'auto', opacity: 1 }}
                        exit={{ height: 0, opacity: 0 }}
                        transition={{ duration: 0.3 }}
                        className="px-5 md:px-6"
                      >
                        <div className="pb-5 md:pb-6 pt-2 flex flex-col md:flex-row gap-6 border-t border-gray-100 mt-2">
                          {/* Image */}
                          {imgSrc && (
                            <div className="w-full md:w-1/3 aspect-video md:aspect-[4/3] rounded-xl overflow-hidden shrink-0 shadow-sm border border-black/5">
                               <img src={imgSrc} alt={mod.title} className="w-full h-full object-cover" />
                            </div>
                          )}
                          {/* Description */}
                          <div className="flex flex-col justify-center">
                            <span className="text-[10px] md:text-xs font-medium tracking-[0.2em] uppercase text-[#C69024] mb-2">Penerangan Modul</span>
                            <p className="text-gray-700 leading-relaxed text-sm md:text-base">
                              {mod.description}
                            </p>
                          </div>
                        </div>
                      </motion.div>
                    )}
                  </AnimatePresence>
                </motion.div>
              );
            })}
          </div>"""

if target in content:
    content = content.replace(target, replacement)
    with open('src/App.tsx', 'w') as f:
        f.write(content)
    print("Replaced with accordion.")
else:
    print("Target not found.")

