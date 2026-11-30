import React, { useState, useEffect } from 'react';
import { motion, AnimatePresence } from 'motion/react';
import { 
  BookOpen, 
  Leaf, 
  Stethoscope, 
  CheckCircle2, 
  ChevronDown, 
  ChevronUp,
  MonitorSmartphone,
  BookMarked,
  ArrowRight,
  ShieldCheck,
  FileText,
  Beaker,
  Users,
  Heart,
  HelpCircle,
  UserX,
  Brain,
  Frown,
  Check,
  BookCopy,
  Tablet,
  FlaskConical,
  Gift,
  Zap,
  Shield,
  X,
  Clock,
  Mail,
  Lock,
  PlayCircle,
  CreditCard,
  Building,
  User,
  Phone
} from 'lucide-react';
import { modules } from './data';

export default function App() {
  const [timeLeft, setTimeLeft] = useState(2 * 24 * 60 * 60);
  const [expandedModule, setExpandedModule] = useState<string | null>(null);

  useEffect(() => {
    const timer = setInterval(() => {
      setTimeLeft(prev => prev > 0 ? prev - 1 : 0);
    }, 1000);
    return () => clearInterval(timer);
  }, []);

  const formatTime = (seconds: number) => {
    const d = Math.floor(seconds / (3600 * 24));
    const h = Math.floor((seconds % (3600 * 24)) / 3600);
    const m = Math.floor((seconds % 3600) / 60);
    const s = Math.floor(seconds % 60);
    return { d, h, m, s };
  };
  
  const timerData = formatTime(timeLeft);



  return (
    <div className="min-h-screen bg-brand-cream text-brand-green font-sans selection:bg-brand-gold/30">
      
      {/* 1. HERO SECTION */}
      <section className="w-full bg-brand-cream relative">
        <div className="absolute top-[3%] md:top-[6%] left-0 w-full flex justify-center z-40">
           <div className="bg-[#B38728] !text-white px-6 py-2 rounded-full text-[11px] md:text-sm font-bold tracking-[0.2em] uppercase shadow-lg border border-[#D4AF37]/30">
             EBOOK + VIDEO COURSE
           </div>
        </div>
        
        <img 
          src="https://kitkecemasanhomeopathy.com/wp-content/uploads/2026/09/ChatGPT-Image-Sep-15-2026-10_45_53-PM.png" 
          alt="Homeopathy 5.0 Hero" 
          className="w-full h-auto block mx-auto max-w-[1920px] relative z-10"
        />
        
        {/* Action Button - Glassmorphism */}
        <div className="absolute bottom-[8%] md:bottom-[10%] left-0 w-full flex justify-center px-4 md:px-6 z-30">
           <button onClick={(e) => { 
             e.preventDefault(); 
             document.getElementById('harga')?.scrollIntoView({ behavior: 'smooth' }); 
           }} className="w-fit min-w-[280px] md:min-w-[340px] flex items-center justify-between p-1.5 pl-5 md:pl-6 bg-gradient-to-r from-[#0d2a1b]/70 to-[#02130a]/70 backdrop-blur-md text-white rounded-full shadow-[0_8px_32px_rgba(0,0,0,0.3)] hover:from-[#0d2a1b]/80 hover:to-[#02130a]/80 hover:-translate-y-1 transition-all duration-300 border border-[#C69024]/60 group relative overflow-hidden">
             {/* Glassmorphism reflection highlight */}
             <div className="absolute top-0 left-0 w-full h-[1px] bg-gradient-to-r from-transparent via-white/30 to-transparent"></div>
             
             <div className="flex items-center gap-3 md:gap-4 pr-4">
               <BookOpen className="w-5 h-5 md:w-6 md:h-6" strokeWidth={1.5} />
               <div className="w-[1px] h-6 md:h-8 bg-white/30"></div>
               <span className="text-lg md:text-2xl font-bold tracking-wide whitespace-nowrap">Dapatkan Sekarang</span>
             </div>
             
             <div className="w-10 h-10 md:w-12 md:h-12 bg-[#B5852A] rounded-full flex items-center justify-center shrink-0 shadow-inner">
               <ArrowRight className="w-5 h-5 text-white group-hover:translate-x-1 transition-transform" />
             </div>
           </button>
        </div>
      </section>

      {/* 2. INFO GAMBAR */}
      <section className="w-full">
        <img 
          src="https://kitkecemasanhomeopathy.com/wp-content/uploads/2026/09/ChatGPT-Image-Sep-15-2026-10_40_37-PM-1.png" 
          alt="Info Lanjut Homeopathy" 
          className="w-full h-auto block mx-auto md:max-w-4xl"
        />
      </section>

      {/* 3. APA YANG ANDA AKAN PELAJARI (17 Modul) */}
      <section className="py-16 md:py-24 bg-[#FAFAF7] relative overflow-hidden w-full">
        {/* Soft shadow/gradient at top right as seen in reference image */}
        <div className="absolute top-0 right-0 w-[400px] h-[400px] bg-black/5 rounded-full blur-[80px] pointer-events-none transform translate-x-1/3 -translate-y-1/3"></div>

        <div className="w-full max-w-4xl mx-auto px-5 sm:px-6 relative z-10">
          
          {/* Header Section */}
          <div className="mb-12 flex flex-col items-center w-full text-center">
            <div className="flex items-center justify-center gap-3 md:gap-4 mb-6">
              <span className="text-[10px] md:text-xs font-medium tracking-[0.2em] uppercase text-gray-700">
                APA YANG ANDA AKAN PELAJARI
              </span>
              <div className="w-12 md:w-16 h-[1px] bg-[#C69024]"></div>
            </div>
            
            <h2 className="font-serif font-bold text-[#143424] mb-6 leading-[1.05] tracking-tight flex items-center justify-center gap-x-3 md:gap-x-5 w-full text-left">
              <div className="flex flex-col relative shrink-0">
                <span className="text-[#C69024] italic text-7xl sm:text-8xl md:text-9xl leading-none pr-1">17</span>
                {/* Angled line */}
                <div className="w-[105%] h-[2px] bg-[#C69024] absolute -bottom-2 md:-bottom-3 -left-1 transform -rotate-3"></div>
              </div>
              <span className="leading-[1.1] text-4xl sm:text-5xl md:text-6xl lg:text-7xl pt-2">Modul Dalam<br/> Satu Ebook</span>
            </h2>
            
            <p className="text-gray-700 text-base md:text-xl max-w-md md:max-w-xl leading-relaxed mx-auto text-center">
              Panduan lengkap, langkah demi langkah<br className="hidden md:block"/> untuk amalan Homeopathy di rumah.
            </p>
          </div>
          
          {/* Modules List - Accordion Minimalism */}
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
          </div>

        </div>
      </section>

      {/* 3.5 BONUS VIDEO SECTION */}
      <section className="pb-4 pt-4 md:pb-8 md:pt-4 bg-[#F7F9F7] relative flex justify-center -mt-8 md:-mt-12 z-20">
        <div className="max-w-[500px] w-full mx-auto px-5 sm:px-6 relative z-10">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            className="w-full bg-[#FAFAF8] rounded-[2rem] shadow-xl overflow-hidden relative flex flex-col items-center text-center pb-12"
          >
            {/* Top Image Section */}
            <div className="relative w-full aspect-[4/4.5] flex-shrink-0">
              <img 
                src="https://kitkecemasanhomeopathy.com/wp-content/uploads/2026/09/3e5da786-3687-44ca-b4da-05932af0faaf-1.png" 
                alt="Video Penerangan" 
                className="w-full h-full object-cover rounded-[2rem]"
              />
              
              {/* Gradient Overlay for Text Readability */}
              <div className="absolute inset-0 bg-gradient-to-br from-black/50 via-black/10 to-transparent rounded-t-[2rem]"></div>
              
              

              {/* Center Play Button */}
              <div className="absolute inset-0 flex items-center justify-center pointer-events-none">
                <div className="w-20 h-20 md:w-24 md:h-24 bg-[#EAE7DF] rounded-full flex items-center justify-center shadow-[0_10px_30px_rgba(0,0,0,0.15)] pointer-events-auto cursor-pointer hover:scale-105 transition-transform border border-white/20">
                  <svg width="24" height="28" viewBox="0 0 24 28" fill="none" xmlns="http://www.w3.org/2000/svg" className="ml-2">
                    <path d="M22.5 12.268C23.8333 13.0378 23.8333 14.9622 22.5 15.732L3.75 26.5574C2.41667 27.3272 0.75 26.365 0.75 24.8253L0.75 3.17468C0.75 1.635 2.41667 0.67279 3.75 1.44259L22.5 12.268Z" fill="#143424"/>
                  </svg>
                </div>
              </div>



              {/* Pill Badge (Absolute positioned to overlap image bottom edge) */}
              <div className="absolute -bottom-6 left-1/2 transform -translate-x-1/2 w-max max-w-[90%] z-10">
                <div className="bg-[#EBECE5] border border-[#D8DBD2] rounded-full px-5 py-3 md:px-6 md:py-3.5 flex items-center gap-4 shadow-md">
                  <Gift className="w-5 h-5 text-[#143424]" strokeWidth={1.5} />
                  <div className="w-[1px] h-5 bg-[#C9D2C4]"></div>
                  <span className="text-[10px] md:text-[11px] font-bold tracking-[0.15em] uppercase text-[#143424]">
                    Istimewa Dalam Pakej Ini
                  </span>
                </div>
              </div>
            </div>

            {/* Bottom Text Section */}
            <div className="pt-16 pb-2 px-8 flex flex-col items-center">
              <h3 className="text-4xl md:text-5xl font-serif text-[#143424] mb-5 leading-[1.1] tracking-tight">
                30 Video Penerangan<br/>
                <span className="italic">Eksklusif</span>
              </h3>
              
              <p className="text-[#3A3A3A] leading-relaxed text-sm max-w-sm mx-auto mb-6">
                Anda akan menerima 30 buah video penerangan eksklusif secara mendalam mengenai setiap jenis penawar yang disediakan. Setiap video ini dikendalikan dan diterangkan sendiri oleh <strong>Dr. (H) Suraya Ariffin</strong>, pakar yang berpengalaman, bagi memastikan anda benar-benar faham cara penggunaan serta manfaat setiap penawar secara optimum demi kesihatan yang lebih baik.
              </p>

              <div className="flex justify-center w-full mb-8">
                <img 
                  src="https://kitkecemasanhomeopathy.com/wp-content/uploads/2026/09/google_drive-logo_brandlogos.net_zrexb-1.png" 
                  alt="Google Drive" 
                  className="h-8 md:h-10 object-contain" 
                />
              </div>

              {/* Bottom Line */}
              <div className="w-[80%] h-[1px] bg-gray-300"></div>
            </div>

          </motion.div>
        </div>
      </section>
      
{/* 1.5 PENGENALAN PENULIS */}

            {/* 8. FPX PAYMENT FORM */}
      <section id="pembayaran" className="pt-8 md:pt-12 pb-16 md:pb-24 bg-[#F7F9F7] relative flex justify-center z-20">
        <div className="max-w-4xl w-full mx-auto px-5 sm:px-6 relative z-10">
          <div className="text-center mb-10">
            <h2 className="text-3xl md:text-5xl font-serif font-bold text-[#143424] mb-4 tracking-tight">Lengkapkan Tempahan Anda</h2>
            <p className="text-gray-600 text-sm md:text-base max-w-lg mx-auto">Sila isikan butiran di bawah untuk membuat pembayaran secara selamat melalui FPX.</p>
          </div>

          <div className="flex flex-col md:flex-row gap-8 items-start">
            {/* Left: Order Summary */}
            <div className="w-full md:w-1/3 order-2 md:order-1 sticky top-8">
              <div className="bg-white rounded-2xl shadow-sm border border-gray-100 p-6 overflow-hidden relative">
                <div className="absolute top-0 left-0 w-full h-2 bg-[#C69024]"></div>
                <h3 className="font-bold text-lg text-gray-900 mb-4 border-b pb-4 mt-2">Ringkasan Pesanan</h3>
                
                <div className="flex items-start gap-4 mb-5">
                  <div className="w-16 h-16 bg-[#F5F7F2] rounded-lg flex items-center justify-center shrink-0 overflow-hidden shadow-sm">
                    <img src="https://kitkecemasanhomeopathy.com/wp-content/uploads/2026/09/3e5da786-3687-44ca-b4da-05932af0faaf-1.png" alt="Produk" className="w-full h-full object-cover" />
                  </div>
                  <div>
                    <p className="text-sm font-bold text-gray-900 leading-snug">E-book Homeopathy 5.0 Beserta 30 Video Ekslusif Panduan Lengkap Homeopathy</p>
                    <p className="text-[11px] text-[#C69024] font-semibold mt-1 tracking-wider uppercase">Pakej Lengkap</p>
                  </div>
                </div>

                <div className="space-y-2 text-sm text-gray-600 mb-4">
                  <div className="flex items-center gap-2">
                    <Check className="w-3.5 h-3.5 text-green-600" />
                    <span>Ebook Panduan Lengkap</span>
                  </div>
                  <div className="flex items-center gap-2">
                    <Check className="w-3.5 h-3.5 text-green-600" />
                    <span>30 Video Eksklusif (RM700)</span>
                  </div>
                </div>

                <div className="border-t border-dashed border-gray-200 pt-4 pb-1 space-y-3">
                  <div className="flex justify-between items-center text-sm text-gray-500">
                    <span>Harga Asal</span>
                    <span className="line-through">RM 780.00</span>
                  </div>
                  <div className="flex justify-between items-center text-sm text-green-600">
                    <span>Diskaun Istimewa</span>
                    <span>- RM 381.00</span>
                  </div>
                </div>
                
                <div className="flex justify-between items-center border-t pt-4 mt-1">
                  <span className="font-bold text-gray-900">Jumlah</span>
                  <span className="font-bold text-2xl text-[#143424]">RM 399.00</span>
                </div>

                <div className="mt-6 flex items-center justify-center gap-1.5 text-[10px] text-gray-400 bg-gray-50 p-2 rounded-lg">
                  <ShieldCheck className="w-3.5 h-3.5" /> Pembayaran dilindungi & selamat 100%
                </div>
              </div>
            </div>

            {/* Right: Payment Form */}
            <div className="w-full md:w-2/3 order-1 md:order-2">
              <div className="bg-white rounded-2xl shadow-xl border border-gray-100 p-6 md:p-8 relative overflow-hidden">
                {/* Decorative background element */}
                <div className="absolute top-0 right-0 w-32 h-32 bg-[#F5F7F2] rounded-bl-full opacity-50 pointer-events-none"></div>

                <form onSubmit={(e) => {
                  e.preventDefault();
                  alert('Sistem akan membawa anda ke portal FPX Bank pilihan anda untuk melengkapkan pembayaran RM 399.00');
                }} className="flex flex-col gap-6 relative z-10">
                  
                  {/* Maklumat Peribadi */}
                  <div>
                    <div className="flex items-center gap-2 mb-4 border-b pb-2">
                      <div className="w-6 h-6 rounded-full bg-[#143424] text-white flex items-center justify-center text-xs font-bold">1</div>
                      <h3 className="text-sm font-bold tracking-widest text-[#143424] uppercase">Maklumat Pembeli</h3>
                    </div>
                    
                    <div className="space-y-4">
                      <div>
                        <label className="block text-xs font-semibold text-gray-700 mb-1.5">Nama Penuh</label>
                        <div className="relative">
                          <div className="absolute inset-y-0 left-0 pl-3.5 flex items-center pointer-events-none">
                            <User className="h-4 w-4 text-gray-400" />
                          </div>
                          <input type="text" required className="block w-full pl-10 pr-4 py-3.5 border border-gray-200 rounded-xl text-sm focus:ring-[#C69024] focus:border-[#C69024] bg-[#FCFCF9] transition-all" placeholder="Nama mengikut kad pengenalan" />
                        </div>
                      </div>
                      
                      <div className="flex flex-col sm:flex-row gap-4">
                        <div className="flex-1">
                          <label className="block text-xs font-semibold text-gray-700 mb-1.5">Emel</label>
                          <div className="relative">
                            <div className="absolute inset-y-0 left-0 pl-3.5 flex items-center pointer-events-none">
                              <Mail className="h-4 w-4 text-gray-400" />
                            </div>
                            <input type="email" required className="block w-full pl-10 pr-4 py-3.5 border border-gray-200 rounded-xl text-sm focus:ring-[#C69024] focus:border-[#C69024] bg-[#FCFCF9] transition-all" placeholder="emel@anda.com" />
                          </div>
                        </div>
                        <div className="flex-1">
                          <label className="block text-xs font-semibold text-gray-700 mb-1.5">No. Telefon</label>
                          <div className="relative">
                            <div className="absolute inset-y-0 left-0 pl-3.5 flex items-center pointer-events-none">
                              <Phone className="h-4 w-4 text-gray-400" />
                            </div>
                            <input type="tel" required className="block w-full pl-10 pr-4 py-3.5 border border-gray-200 rounded-xl text-sm focus:ring-[#C69024] focus:border-[#C69024] bg-[#FCFCF9] transition-all" placeholder="0123456789" />
                          </div>
                        </div>
                      </div>
                    </div>
                  </div>

                  {/* Kaedah Pembayaran (FPX) */}
                  <div className="mt-2">
                    <div className="flex items-center gap-2 mb-4 border-b pb-2">
                      <div className="w-6 h-6 rounded-full bg-[#143424] text-white flex items-center justify-center text-xs font-bold">2</div>
                      <h3 className="text-sm font-bold tracking-widest text-[#143424] uppercase">Kaedah Pembayaran</h3>
                    </div>

                    <div className="bg-white border-2 border-[#143424] rounded-xl p-5 flex flex-col gap-5 relative overflow-hidden shadow-sm">
                      <div className="absolute top-0 right-0 bg-[#143424] text-white text-[9px] font-bold px-3 py-1 rounded-bl-lg uppercase tracking-wider">
                        Pilihan Utama
                      </div>
                      
                      <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 mt-1">
                        <div className="flex items-center gap-3">
                          <div className="w-12 h-12 bg-[#F5F7F2] rounded-full flex items-center justify-center shadow-inner shrink-0">
                            <Building className="w-5 h-5 text-[#143424]" />
                          </div>
                          <div>
                            <p className="text-base font-bold text-gray-900 leading-none mb-1">FPX Online Banking</p>
                            <p className="text-xs text-gray-500">Maybank, CIMB, RHB & lain-lain</p>
                          </div>
                        </div>
                        

                      </div>

                      <div>
                        <label className="block text-xs font-semibold text-gray-700 mb-1.5">Pilih Bank Anda</label>
                        <div className="relative">
                          <div className="absolute inset-y-0 left-0 pl-3.5 flex items-center pointer-events-none">
                            <Building className="h-4 w-4 text-[#143424]" />
                          </div>
                          <select required className="block w-full pl-10 pr-10 py-3.5 border border-[#C9D2C4] rounded-xl text-sm focus:ring-[#C69024] focus:border-[#C69024] bg-white appearance-none cursor-pointer font-medium shadow-sm transition-all hover:border-[#143424]">
                            <option value="">-- Sila Pilih Bank --</option>
                            <option value="maybank2u">Maybank2u</option>
                            <option value="cimb">CIMB Clicks</option>
                            <option value="rhb">RHB Now</option>
                            <option value="pbe">Public Bank</option>
                            <option value="hlb">Hong Leong Connect</option>
                            <option value="ambank">AmBank</option>
                            <option value="bsn">BSN</option>
                            <option value="bankislam">Bank Islam</option>
                            <option value="affin">Affin Bank</option>
                          </select>
                          <div className="absolute inset-y-0 right-0 pr-3.5 flex items-center pointer-events-none">
                            <ChevronDown className="h-4 w-4 text-gray-500" />
                          </div>
                        </div>
                      </div>
                    </div>
                  </div>

                  {/* Submit Button */}
                  <div className="mt-4">
                    <button type="submit" className="w-full flex items-center justify-center gap-2 px-6 py-4 bg-[#143424] text-white text-base font-bold rounded-xl shadow-[0_10px_20px_rgba(20,52,36,0.2)] hover:bg-[#1A4530] hover:-translate-y-1 hover:shadow-[0_15px_30px_rgba(20,52,36,0.3)] transition-all duration-300">
                      <Lock className="w-4 h-4" /> SAHKAN & BAYAR RM 399.00
                    </button>
                    
                    <p className="text-center text-[10px] text-gray-400 mt-4 leading-relaxed max-w-sm mx-auto">
                      Dengan menekan butang bayar, anda bersetuju dengan terma dan syarat. Maklumat peribadi anda disulitkan sepenuhnya.
                    </p>
                  </div>
                </form>
              </div>
            </div>

          </div>
        </div>
      </section>

      {/* FOOTER */}
      <footer className="bg-gray-100 py-12 text-center text-xs">
        <div className="max-w-7xl mx-auto px-6 flex flex-col md:flex-row justify-between items-center gap-4">
          <p>&copy; {new Date().getFullYear()} Sumur Dingin Wellness. Hak Cipta Terpelihara.</p>
          <div className="flex gap-4">
            <a href="#" className="hover:text-brand-gold transition-colors">Terma & Syarat</a>
            <a href="#" className="hover:text-brand-gold transition-colors">Polisi Privasi</a>
          </div>
        </div>
      </footer>

      {/* WhatsApp Floating Button */}
      <a 
        href="https://wa.me/60125161276?text=Assalamualaikum,%20saya%20nak%20bertanya%20tentang%20E-book%20Homeopathy%205.0"
        target="_blank"
        rel="noopener noreferrer"
        className="fixed bottom-6 right-6 z-50 bg-[#25D366] text-white p-4 rounded-full shadow-2xl hover:bg-[#128C7E] transition-all hover:-translate-y-1 group"
        aria-label="WhatsApp Kami"
      >
        <span className="absolute right-full mr-4 top-1/2 -translate-y-1/2 bg-white text-[#143424] text-sm font-bold px-4 py-2 rounded-xl shadow-lg opacity-0 group-hover:opacity-100 transition-opacity whitespace-nowrap pointer-events-none">
          Hubungi Kami
        </span>
        <svg viewBox="0 0 24 24" className="w-8 h-8" style={{ fill: "white", color: "white" }}>
          <path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.086 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413z"/>
        </svg>
      </a>

      
    </div>
  );
}
