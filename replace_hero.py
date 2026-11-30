import re

with open('src/App.tsx', 'r') as f:
    content = f.read()

start_marker = "{/* 1. HERO SECTION */}"
end_marker = "{/* 1.5 PENGENALAN PENULIS */}"

new_section = """{/* 1. HERO SECTION */}
      <section className="w-full bg-brand-cream relative">
        <div className="absolute top-[3%] md:top-[6%] left-0 w-full flex justify-center z-40">
           <div className="bg-[#B38728] text-white px-6 py-2 rounded-full text-[10px] md:text-xs font-bold tracking-[0.2em] uppercase shadow-lg">
             EBOOK + VIDEO
           </div>
        </div>
        
        <img 
          src="https://kitkecemasanhomeopathy.com/wp-content/uploads/2026/09/ChatGPT-Image-Sep-10-2026-04_50_36-PM.png" 
          alt="Homeopathy 5.0 Hero" 
          className="w-full h-auto block mx-auto max-w-[1920px] relative z-10"
        />
        
        {/* Action Button - Glassmorphism */}
        <div className="absolute bottom-[8%] md:bottom-[10%] left-0 w-full flex justify-center px-4 md:px-6 z-30">
           <button onClick={(e) => { 
             e.preventDefault(); 
             document.getElementById('harga')?.scrollIntoView({ behavior: 'smooth' }); 
           }} className="w-full max-w-[320px] md:max-w-[400px] flex items-center justify-between px-6 py-4 md:py-5 bg-black/40 backdrop-blur-md text-white rounded-full shadow-[0_8px_32px_rgba(0,0,0,0.5)] hover:bg-black/50 hover:-translate-y-1 transition-all duration-300 border border-white/20 relative overflow-hidden group">
             {/* Glow effect */}
             <div className="absolute inset-0 rounded-full border border-[#D4AF37]/50 shadow-[0_0_15px_rgba(212,175,55,0.4)_inset]"></div>
             
             <div className="flex items-center gap-4 z-10 relative">
               <BookOpen className="w-6 h-6 md:w-7 md:h-7 opacity-90" strokeWidth={1.5} />
               <span className="text-base md:text-xl font-serif font-medium tracking-wide">Dapatkan Sekarang</span>
             </div>
             
             <div className="w-10 h-10 md:w-12 md:h-12 bg-[#B38728] rounded-full flex items-center justify-center shrink-0 z-10 relative">
               <ArrowRight className="w-5 h-5 md:w-6 md:h-6 text-white group-hover:translate-x-1 transition-transform" />
             </div>
           </button>
        </div>
      </section>

      """

idx_start = content.find(start_marker)
idx_end = content.find(end_marker)

if idx_start != -1 and idx_end != -1:
    new_content = content[:idx_start] + new_section + content[idx_end:]
    with open('src/App.tsx', 'w') as f:
        f.write(new_content)
    print("Successfully replaced hero section.")
else:
    print("Markers not found.")
