import re

with open('src/App.tsx', 'r') as f:
    content = f.read()

# Add PlayCircle import
content = content.replace("  Lock\n} from 'lucide-react';", "  Lock,\n  PlayCircle\n} from 'lucide-react';")

new_section = """
      {/* 3.5 BONUS VIDEO SECTION */}
      <section className="py-12 md:py-20 bg-[#F7F9F7] relative overflow-hidden">
        <div className="max-w-5xl mx-auto px-5 sm:px-6 relative z-10">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            className="bg-gradient-to-br from-[#1A3626] to-[#0F281B] rounded-[2rem] p-8 md:p-12 shadow-2xl relative overflow-hidden flex flex-col md:flex-row items-center gap-8 md:gap-12"
          >
            {/* Background Pattern */}
            <div className="absolute inset-0 opacity-10" style={{backgroundImage: 'radial-gradient(circle at center, #ffffff 1px, transparent 1px)', backgroundSize: '24px 24px'}}></div>
            <div className="absolute -top-24 -right-24 w-64 h-64 bg-[#C69024] rounded-full mix-blend-overlay filter blur-[60px] opacity-60 pointer-events-none"></div>

            {/* Icon / Visual Side */}
            <div className="w-full md:w-1/3 flex justify-center relative z-10">
              <div className="w-32 h-32 md:w-40 md:h-40 bg-white/10 rounded-full flex items-center justify-center backdrop-blur-sm border border-white/20 shadow-[0_0_40px_rgba(198,144,36,0.3)]">
                <PlayCircle className="w-16 h-16 md:w-20 md:h-20 text-[#D4AF37]" strokeWidth={1.5} />
              </div>
            </div>

            {/* Text Side */}
            <div className="w-full md:w-2/3 relative z-10 text-center md:text-left">
              <div className="inline-flex items-center gap-2 bg-[#D4AF37]/20 text-[#D4AF37] px-4 py-1.5 rounded-full mb-4 text-xs md:text-sm font-bold tracking-widest uppercase border border-[#D4AF37]/30">
                <Gift className="w-4 h-4" /> Istimewa Dalam Pakej Ini
              </div>
              <h3 className="text-3xl md:text-4xl font-serif font-bold text-white mb-4 leading-tight">
                30 Video Penerangan Eksklusif
              </h3>
              <p className="text-white/80 text-base md:text-lg leading-relaxed">
                Anda akan menerima 30 buah video penerangan eksklusif secara mendalam mengenai setiap jenis penawar yang disediakan. Setiap video ini dikendalikan dan diterangkan sendiri oleh <strong className="text-white">Dr. (H) Suraya Ariffin</strong>, pakar yang berpengalaman, bagi memastikan anda benar-benar faham cara penggunaan serta manfaat setiap penawar secara optimum demi kesihatan yang lebih baik.
              </p>
            </div>
          </motion.div>
        </div>
      </section>

"""

idx = content.find("{/* 1.5 PENGENALAN PENULIS */}")
if idx != -1:
    content = content[:idx] + new_section + content[idx:]
    with open('src/App.tsx', 'w') as f:
        f.write(content)
    print("Section inserted.")
else:
    print("Could not find insertion point.")
