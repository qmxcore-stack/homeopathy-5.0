import re

with open('src/App.tsx', 'r') as f:
    content = f.read()

# Make sure imports are added
if "CreditCard" not in content:
    content = content.replace("PlayCircle\n} from 'lucide-react';", "PlayCircle,\n  CreditCard,\n  Building,\n  User,\n  Phone\n} from 'lucide-react';")

# Find the section to replace
idx_start = content.find("{/* 8. HARGA (Tawaran Istimewa - Image Based with Real Button) */}")
idx_end = content.find("{/* FOOTER */}")

replacement = """      {/* 8. FPX PAYMENT FORM */}
      <section id="pembayaran" className="py-16 md:py-24 bg-[#F7F9F7] relative flex justify-center">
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
                    <p className="text-sm font-bold text-gray-900 leading-snug">Kit Kecemasan Homeopathy 5.0</p>
                    <p className="text-[11px] text-[#C69024] font-semibold mt-1 tracking-wider uppercase">Pakej Digital</p>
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
                    <span className="line-through">RM 199.00</span>
                  </div>
                  <div className="flex justify-between items-center text-sm text-green-600">
                    <span>Diskaun Istimewa</span>
                    <span>- RM 100.00</span>
                  </div>
                </div>
                
                <div className="flex justify-between items-center border-t pt-4 mt-1">
                  <span className="font-bold text-gray-900">Jumlah</span>
                  <span className="font-bold text-2xl text-[#143424]">RM 99.00</span>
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
                  alert('Sistem akan membawa anda ke portal FPX Bank pilihan anda untuk melengkapkan pembayaran RM 99.00');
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

                    <div className="bg-[#F5F7F2] border-2 border-[#D5DDD0] rounded-xl p-5 flex flex-col gap-5">
                      
                      <div className="flex items-center justify-between">
                        <div className="flex items-center gap-3">
                          <div className="w-10 h-10 bg-white rounded-lg flex items-center justify-center shadow-sm">
                            <CreditCard className="w-5 h-5 text-[#143424]" />
                          </div>
                          <div>
                            <p className="text-sm font-bold text-gray-900">Perbankan Dalam Talian (FPX)</p>
                            <p className="text-[11px] text-gray-600">Terus dari akaun bank anda.</p>
                          </div>
                        </div>
                        <img src="https://cdn.worldvectorlogo.com/logos/fpx.svg" alt="FPX Logo" className="h-6 object-contain" />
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
                      <Lock className="w-4 h-4" /> SAHKAN & BAYAR RM 99.00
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
"""

if idx_start != -1 and idx_end != -1:
    new_content = content[:idx_start] + replacement + "\n      " + content[idx_end:]
    with open('src/App.tsx', 'w') as f:
        f.write(new_content)
    print("Section replaced successfully.")
else:
    print("Could not find start or end.", idx_start, idx_end)

