with open('src/App.tsx', 'r') as f:
    content = f.read()

target = """        <div className="absolute bottom-[8%] md:bottom-[10%] left-0 w-full flex justify-center px-4 md:px-6 z-30">
           <button onClick={(e) => { 
             e.preventDefault(); 
             document.getElementById('harga')?.scrollIntoView({ behavior: 'smooth' }); 
           }} className="w-full max-w-[320px] md:max-w-[400px] flex items-center justify-between px-6 py-4 md:py-5 bg-black/40 backdrop-blur-md text-white rounded-full shadow-[0_8px_32px_rgba(0,0,0,0.5)] hover:bg-black/50 hover:-translate-y-1 transition-all duration-300 border border-white/20 relative overflow-hidden group">
             {/* Glow effect */}
             <div className="absolute inset-0 rounded-full border border-[#D4AF37]/50 shadow-[0_0_15px_rgba(212,175,55,0.4)_inset]"></div>
             
             <div className="flex items-center gap-4 z-10 relative">
               <BookOpen className="w-6 h-6 md:w-7 md:h-7 opacity-90" strokeWidth={1.5} />
               <span className="text-xl md:text-2xl font-serif font-bold tracking-wide">Dapatkan Sekarang</span>
             </div>
             
             <div className="w-10 h-10 md:w-12 md:h-12 bg-[#B38728] rounded-full flex items-center justify-center shrink-0 z-10 relative">
               <ArrowRight className="w-5 h-5 md:w-6 md:h-6 text-white group-hover:translate-x-1 transition-transform" />
             </div>
           </button>
        </div>"""

replacement = """        <div className="absolute bottom-[8%] md:bottom-[10%] left-0 w-full flex justify-center px-4 md:px-6 z-30">
           <button onClick={(e) => { 
             e.preventDefault(); 
             document.getElementById('harga')?.scrollIntoView({ behavior: 'smooth' }); 
           }} className="w-full max-w-[340px] md:max-w-[420px] flex items-center justify-between p-2 pl-6 md:pl-8 bg-gradient-to-r from-[#0d2a1b] to-[#02130a] text-white rounded-full shadow-2xl hover:-translate-y-1 transition-all duration-300 border border-[#C69024] group">
             
             <div className="flex items-center gap-4 md:gap-5">
               <BookOpen className="w-6 h-6 md:w-8 md:h-8" strokeWidth={1.5} />
               <div className="w-[1px] h-8 md:h-10 bg-white/30"></div>
               <span className="text-lg md:text-2xl font-bold tracking-wide">Dapatkan Sekarang</span>
             </div>
             
             <div className="w-12 h-12 md:w-14 md:h-14 bg-[#B5852A] rounded-full flex items-center justify-center shrink-0 shadow-inner">
               <ArrowRight className="w-6 h-6 text-white group-hover:translate-x-1 transition-transform" />
             </div>
           </button>
        </div>"""

if target in content:
    content = content.replace(target, replacement)
    with open('src/App.tsx', 'w') as f:
        f.write(content)
    print("Button updated successfully")
else:
    print("Target not found")
