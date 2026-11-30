import re

with open("src/App.tsx", "r") as f:
    content = f.read()

start_marker = "{/* Newsletter Popup Modal */}"
end_marker = "</AnimatePresence>"

new_modal = """{/* Newsletter Popup Modal */}
      <AnimatePresence>
        {showNewsletter && (
          <motion.div 
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            className="fixed inset-0 z-[100] flex items-center justify-center p-4 bg-black/60 backdrop-blur-sm overflow-y-auto py-10"
          >
            <motion.div 
              initial={{ scale: 0.95, opacity: 0, y: 20 }}
              animate={{ scale: 1, opacity: 1, y: 0 }}
              exit={{ scale: 0.95, opacity: 0, y: 20 }}
              className="bg-[#FAFAF7] rounded-[2rem] w-full max-w-5xl shadow-2xl relative overflow-hidden text-left border-0 flex flex-col md:flex-row my-auto"
            >
              <button 
                onClick={() => setShowNewsletter(false)}
                className="absolute top-4 right-4 md:top-6 md:right-6 text-gray-500 hover:text-gray-800 bg-gray-200/60 hover:bg-gray-300 rounded-full p-2.5 transition-colors z-20"
              >
                <X className="w-5 h-5" />
              </button>

              {isNewsletterSubmitted ? (
                <div className="w-full py-20 px-8 flex flex-col items-center justify-center min-h-[400px]">
                  <div className="w-24 h-24 bg-green-100 rounded-full flex items-center justify-center mb-8">
                    <CheckCircle2 className="w-12 h-12 text-green-600" />
                  </div>
                  <h3 className="text-3xl md:text-4xl font-serif text-brand-green mb-4">Terima Kasih!</h3>
                  <p className="font-sans text-gray-600 text-center max-w-md text-lg">
                    Pautan telah dihantar ke e-mel anda. Sila semak peti masuk (atau folder spam) untuk muat turun Chapter 1 & 2 secara percuma.
                  </p>
                </div>
              ) : (
                <div className="flex flex-col w-full">
                  {/* Top Split Area */}
                  <div className="flex flex-col md:flex-row w-full">
                    {/* Left Side: Image / Visual */}
                    <div className="w-full md:w-5/12 bg-gradient-to-br from-[#1A3626] to-[#0F281B] relative flex flex-col items-center justify-center p-8 md:p-12 min-h-[350px] md:min-h-0">
                      <div className="absolute inset-0 opacity-20" style={{backgroundImage: 'radial-gradient(circle at center, #ffffff 1px, transparent 1px)', backgroundSize: '24px 24px'}}></div>
                      <img 
                        src="https://kitkecemasanhomeopathy.com/wp-content/uploads/2026/09/ChatGPT-Image-Sep-7-2026-05_10_36-PM.png" 
                        alt="Homeopathy 5.0 Cover" 
                        className="w-full max-w-[220px] md:max-w-[280px] h-auto object-contain drop-shadow-2xl z-10"
                      />
                      <div className="absolute bottom-8 left-8 right-8 z-10 border-t border-white/20 pt-4 mt-auto">
                        <p className="font-serif italic text-white/90 text-lg md:text-xl leading-snug">
                          Ilmu hari ini,<br/>untuk kesihatan esok.
                        </p>
                      </div>
                    </div>

                    {/* Right Side: Content */}
                    <div className="w-full md:w-7/12 p-8 md:p-10 lg:p-14 flex flex-col justify-center bg-[#FAFAF7]">
                      {/* Akses Percuma label */}
                      <div className="flex items-center gap-3 mb-6">
                        <div className="w-8 h-[1.5px] bg-[#D4AF37]"></div>
                        <span className="text-xs font-bold tracking-[0.2em] text-gray-800 uppercase">Akses Percuma</span>
                      </div>

                      <h2 className="font-serif text-5xl md:text-6xl lg:text-7xl leading-[1.1] text-[#1A3626] mb-3">
                        Homeopathy<br/>
                        <span className="text-[#D4AF37]">5.0</span>
                      </h2>
                      
                      <p className="font-serif text-xl md:text-2xl text-gray-800 mb-6 leading-snug">
                        Panduan Lengkap Dari Asas<br className="hidden md:block" /> Hingga Praktikal
                      </p>

                      <p className="text-gray-700 mb-8 text-base leading-relaxed max-w-md">
                        Dapatkan akses awal kepada Chapter 1 & Chapter 2 secara percuma terus ke e-mel anda.
                      </p>

                      <form onSubmit={handleNewsletterSubmit} action="mailto:suraya.sekalam@gmail.com" method="post" encType="text/plain" className="space-y-4 mb-4">
                        <div className="relative">
                          <div className="absolute inset-y-0 left-0 pl-4 flex items-center pointer-events-none">
                            <Mail className="h-5 w-5 text-gray-400" />
                          </div>
                          <input 
                            name="Email"
                            type="email" 
                            required
                            placeholder="Masukkan alamat e-mel anda..." 
                            value={newsletterEmail}
                            onChange={(e) => setNewsletterEmail(e.target.value)}
                            className="w-full pl-12 pr-4 py-4 text-base bg-white border border-gray-200 rounded-xl focus:outline-none focus:ring-2 focus:ring-[#1A3626] focus:border-transparent transition-all placeholder:text-gray-400"
                          />
                        </div>
                        <button 
                          type="submit"
                          className="w-full flex items-center justify-between py-4 px-6 bg-[#1A3626] text-white font-bold rounded-xl shadow-lg hover:bg-[#254A34] transition-colors group"
                        >
                          <span className="text-lg">Dapatkan Akses Percuma</span>
                          <ArrowRight className="w-5 h-5 group-hover:translate-x-1 transition-transform" />
                        </button>
                      </form>

                      <div className="flex items-center justify-center md:justify-start gap-2 text-xs text-gray-500 mb-10">
                        <Lock className="w-3.5 h-3.5" /> 100% percuma. Data anda selamat.
                      </div>

                      {/* Features row */}
                      <div className="grid grid-cols-4 gap-2 border-t border-gray-200 pt-8">
                        <div className="flex flex-col items-center md:items-start text-center md:text-left">
                          <BookOpen className="w-6 h-6 text-gray-700 mb-2" strokeWidth={1.5} />
                          <p className="text-[10px] md:text-[11px] text-gray-600 leading-tight font-medium">17 Modul<br/>Tersusun</p>
                        </div>
                        <div className="flex flex-col items-center md:items-start text-center md:text-left border-l border-gray-200 pl-2 md:pl-4">
                          <FileText className="w-6 h-6 text-gray-700 mb-2" strokeWidth={1.5} />
                          <p className="text-[10px] md:text-[11px] text-gray-600 leading-tight font-medium">Rujukan<br/>Menyeluruh</p>
                        </div>
                        <div className="flex flex-col items-center md:items-start text-center md:text-left border-l border-gray-200 pl-2 md:pl-4">
                          <Leaf className="w-6 h-6 text-gray-700 mb-2" strokeWidth={1.5} />
                          <p className="text-[10px] md:text-[11px] text-gray-600 leading-tight font-medium">Ilmu<br/>Praktikal</p>
                        </div>
                        <div className="flex flex-col items-center md:items-start text-center md:text-left border-l border-gray-200 pl-2 md:pl-4">
                          <Users className="w-6 h-6 text-gray-700 mb-2" strokeWidth={1.5} />
                          <p className="text-[10px] md:text-[11px] text-gray-600 leading-tight font-medium">Sesuai untuk<br/>Semua Peringkat</p>
                        </div>
                      </div>
                    </div>
                  </div>

                  {/* Bottom Bar */}
                  <div className="mx-4 mb-4 md:mx-8 md:mb-8 mt-0 bg-[#EAF0EB] rounded-2xl p-6 md:p-8 flex flex-col md:flex-row items-center justify-between gap-6 md:gap-12">
                    <div className="flex items-center gap-6 md:w-2/3">
                      <div className="w-14 h-14 shrink-0 bg-[#DCE4DF] rounded-full flex items-center justify-center">
                        <Mail className="w-6 h-6 text-[#1A3626]" />
                      </div>
                      <div>
                        <h4 className="font-bold text-gray-800 text-sm md:text-base mb-1">Terima perkongsian terbaru terus ke inbox anda.</h4>
                        <p className="text-gray-600 text-xs md:text-sm">Tip, artikel dan update berkaitan kesihatan semula jadi.</p>
                      </div>
                    </div>
                    
                    <div className="md:w-1/3 border-t md:border-t-0 md:border-l border-gray-300 pt-6 md:pt-0 md:pl-8 flex flex-col justify-center">
                      <div className="w-8 h-[1px] bg-[#1A3626] mb-3 hidden md:block"></div>
                      <h4 className="font-bold text-gray-800 text-sm md:text-base mb-1">No spam.</h4>
                      <p className="text-gray-600 text-xs md:text-sm leading-tight">Hanya perkongsian yang bermanfaat untuk anda.</p>
                    </div>
                  </div>

                </div>
              )}
            </motion.div>
          </motion.div>
        )}
      </AnimatePresence>"""

idx_start = content.find(start_marker)
idx_end = content.find(end_marker, idx_start)

if idx_start != -1 and idx_end != -1:
    new_content = content[:idx_start] + new_modal + content[idx_end + len(end_marker):]
    with open("src/App.tsx", "w") as f:
        f.write(new_content)
    print("Replaced successfully")
else:
    print("Could not find markers")
