import re

with open('src/App.tsx', 'r') as f:
    content = f.read()

target = """            {/* Icon / Visual Side */}
            <div className="w-full md:w-1/3 flex justify-center relative z-10">
              <div className="w-32 h-32 md:w-40 md:h-40 bg-white/10 rounded-full flex items-center justify-center backdrop-blur-sm border border-white/20 shadow-[0_0_40px_rgba(198,144,36,0.3)]">
                <PlayCircle className="w-16 h-16 md:w-20 md:h-20 text-[#D4AF37]" strokeWidth={1.5} />
              </div>
            </div>

            {/* Text Side */}
            <div className="w-full md:w-2/3 relative z-10 text-center md:text-left">"""

replacement = """            {/* Visual Side (Thumbnail) */}
            <div className="w-full md:w-1/2 flex justify-center relative z-10">
              <div className="relative w-full aspect-video rounded-xl md:rounded-2xl overflow-hidden shadow-2xl border border-white/10 group cursor-pointer">
                {/* Thumbnail Image */}
                <img 
                  src="https://kitkecemasanhomeopathy.com/wp-content/uploads/2026/09/3e5da786-3687-44ca-b4da-05932af0faaf-1.png" 
                  alt="30 Video Penerangan Eksklusif" 
                  className="w-full h-full object-cover transition-transform duration-700 group-hover:scale-105"
                />
                
                {/* Dark Overlay */}
                <div className="absolute inset-0 bg-black/20 transition-colors duration-300 group-hover:bg-black/40"></div>
                
                {/* Play Button */}
                <div className="absolute inset-0 flex items-center justify-center">
                  <div className="w-16 h-16 md:w-20 md:h-20 bg-[#D4AF37] rounded-full flex items-center justify-center shadow-[0_0_30px_rgba(212,175,55,0.4)] transition-transform duration-300 group-hover:scale-110">
                    <PlayCircle className="w-8 h-8 md:w-10 md:h-10 text-[#1A3626] ml-1" strokeWidth={1.5} />
                  </div>
                </div>
              </div>
            </div>

            {/* Text Side */}
            <div className="w-full md:w-1/2 relative z-10 text-center md:text-left">"""

if target in content:
    content = content.replace(target, replacement)
    with open('src/App.tsx', 'w') as f:
        f.write(content)
    print("Replaced video visual section.")
else:
    print("Target not found.")

