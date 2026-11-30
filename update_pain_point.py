import re

with open('src/App.tsx', 'r') as f:
    content = f.read()

start_marker = "{/* 2. PAIN POINT - NEW DESIGN */}"
end_marker = "{/* 3. APA YANG ANDA AKAN PELAJARI (17 Modul) */}"

new_section = """{/* 2. PAIN POINT - NEW DESIGN */}
      <section className="pt-16 pb-24 md:pt-20 md:pb-28 bg-[#FAFAF7] relative overflow-hidden text-center shadow-[inset_0_20px_20px_-20px_rgba(0,0,0,0.05)]">
        
        {/* Decorative elements - Subtle Leaves/Shadows */}
        <div className="absolute top-0 left-0 w-64 h-64 bg-[radial-gradient(ellipse_at_top_left,_var(--tw-gradient-stops))] from-brand-green/5 to-transparent pointer-events-none"></div>
        <div className="absolute bottom-0 right-0 w-64 h-64 bg-[radial-gradient(ellipse_at_bottom_right,_var(--tw-gradient-stops))] from-brand-gold/10 to-transparent pointer-events-none"></div>

        <div className="max-w-4xl mx-auto px-4 sm:px-6 relative z-10 flex flex-col items-center">
          
          {/* Top Label */}
          <div className="flex items-center justify-center gap-4 mb-8">
            <div className="w-10 md:w-16 h-[1px] bg-gray-400"></div>
            <span className="text-[10px] md:text-[11px] font-bold tracking-[0.25em] uppercase text-gray-800">
              Anda Tak Sendirian
            </span>
            <div className="w-10 md:w-16 h-[1px] bg-gray-400"></div>
          </div>

          {/* Headline */}
          <h2 className="text-4xl md:text-5xl lg:text-6xl font-serif font-bold text-[#143424] mb-6 leading-[1.15] max-w-4xl mx-auto tracking-tight">
            Selama ini nak belajar<br className="hidden md:block"/> Homeopathy, tapi tak tahu<br className="md:hidden"/>
            <span className="text-[#C69024] relative inline-block md:ml-3">
              nak mula dari mana?
              <svg className="absolute w-[105%] h-4 -bottom-1 -left-1 text-[#C69024]/80 opacity-80" viewBox="0 0 100 20" preserveAspectRatio="none">
                <path d="M0 15 Q 50 0 100 15" fill="none" stroke="currentColor" strokeWidth="4" strokeLinecap="round"/>
              </svg>
            </span>
          </h2>

          {/* Subtext */}
          <p className="text-gray-700 text-base md:text-lg max-w-2xl mx-auto mb-16 leading-relaxed font-medium px-4">
            Ramai yang berminat, tapi keliru dengan terlalu banyak maklumat. Jika anda rasa begini, anda tidak keseorangan.
          </p>

          {/* Pill Divider */}
          <div className="w-full max-w-4xl relative mb-12">
            <div className="w-full h-[1px] bg-gray-300 absolute left-0 top-1/2 -translate-y-1/2"></div>
            <div className="bg-[#143424] text-white px-8 md:px-10 py-3.5 md:py-4 rounded-full text-xs md:text-sm font-bold tracking-[0.2em] uppercase relative inline-block shadow-md">
              Mungkin Anda Pernah:
            </div>
          </div>

          {/* List Items / Cards */}
          <div className="flex flex-col gap-4 md:gap-5 max-w-2xl mx-auto mb-16 w-full">
            {/* Card 1 */}
            <motion.div 
              initial={{ opacity: 0, y: 20 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ delay: 0.1 }}
              className="bg-[#F2F5F3] rounded-[1.5rem] p-5 md:p-6 flex items-center gap-5 md:gap-6 shadow-sm border border-black/5"
            >
              <div className="w-16 h-16 md:w-20 md:h-20 shrink-0 rounded-full bg-[#E4EBE6] flex items-center justify-center border border-black/5">
                <BookOpen className="w-8 h-8 md:w-10 md:h-10 text-[#143424]" strokeWidth={1.25} />
              </div>
              <div className="w-[1px] h-12 md:h-14 bg-gray-300/80"></div>
              <p className="text-gray-800 text-left text-sm md:text-lg font-medium leading-snug">
                Baca banyak sumber tetapi susah nak susun kefahaman.
              </p>
            </motion.div>

            {/* Card 2 */}
            <motion.div 
              initial={{ opacity: 0, y: 20 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ delay: 0.2 }}
              className="bg-[#F2F5F3] rounded-[1.5rem] p-5 md:p-6 flex items-center gap-5 md:gap-6 shadow-sm border border-black/5"
            >
              <div className="w-16 h-16 md:w-20 md:h-20 shrink-0 rounded-full bg-[#E4EBE6] flex items-center justify-center border border-black/5 relative">
                <div className="absolute top-2.5 font-bold text-[#143424] text-sm tracking-widest">???</div>
                <Frown className="w-8 h-8 md:w-10 md:h-10 text-[#143424] mt-2" strokeWidth={1.25} />
              </div>
              <div className="w-[1px] h-12 md:h-14 bg-gray-300/80"></div>
              <p className="text-gray-800 text-left text-sm md:text-lg font-medium leading-snug">
                Keliru dengan istilah dan prinsip Homeopathy.
              </p>
            </motion.div>

            {/* Card 3 */}
            <motion.div 
              initial={{ opacity: 0, y: 20 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ delay: 0.3 }}
              className="bg-[#F2F5F3] rounded-[1.5rem] p-5 md:p-6 flex items-center gap-5 md:gap-6 shadow-sm border border-black/5"
            >
              <div className="w-16 h-16 md:w-20 md:h-20 shrink-0 rounded-full bg-[#E4EBE6] flex items-center justify-center border border-black/5">
                <Leaf className="w-8 h-8 md:w-10 md:h-10 text-[#143424]" strokeWidth={1.25} />
              </div>
              <div className="w-[1px] h-12 md:h-14 bg-gray-300/80"></div>
              <p className="text-gray-800 text-left text-sm md:text-lg font-medium leading-snug">
                Tak pasti maklumat mana yang betul dan boleh dipercayai.
              </p>
            </motion.div>

            {/* Card 4 */}
            <motion.div 
              initial={{ opacity: 0, y: 20 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ delay: 0.4 }}
              className="bg-[#F2F5F3] rounded-[1.5rem] p-5 md:p-6 flex items-center gap-5 md:gap-6 shadow-sm border border-black/5"
            >
              <div className="w-16 h-16 md:w-20 md:h-20 shrink-0 rounded-full bg-[#E4EBE6] flex items-center justify-center border border-black/5">
                <Users className="w-8 h-8 md:w-10 md:h-10 text-[#143424]" strokeWidth={1.25} />
              </div>
              <div className="w-[1px] h-12 md:h-14 bg-gray-300/80"></div>
              <p className="text-gray-800 text-left text-sm md:text-lg font-medium leading-snug">
                Rasa tiada tempat untuk bertanya dan berbincang.
              </p>
            </motion.div>
          </div>

          {/* Bottom Quote */}
          <div className="flex items-center justify-center gap-4 md:gap-6 w-full max-w-xl mx-auto mt-4">
            <div className="w-12 md:w-24 h-[1px] bg-gray-400"></div>
            <p className="font-serif italic text-2xl md:text-3xl text-[#4A5A52] leading-snug text-center">
              Ilmu hari ini,<br className="md:hidden"/> untuk kehidupan esok.
            </p>
            <div className="w-12 md:w-24 h-[1px] bg-gray-400"></div>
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
    print("Successfully replaced pain point section.")
else:
    print("Markers not found.")
