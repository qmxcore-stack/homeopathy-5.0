import re

with open('src/App.tsx', 'r') as f:
    content = f.read()

target = """                    <div className="bg-[#F5F7F2] border-2 border-[#D5DDD0] rounded-xl p-5 flex flex-col gap-5">
                      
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
                      </div>"""

replacement = """                    <div className="bg-white border-2 border-[#143424] rounded-xl p-5 flex flex-col gap-5 relative overflow-hidden shadow-sm">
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
                        
                        <div className="flex items-center gap-3">
                           {/* Bank color dots indicating supported banks */}
                           <div className="flex -space-x-2">
                             <div className="w-8 h-8 rounded-full bg-[#FFCC00] border-2 border-white shadow-sm flex items-center justify-center z-30">
                               <span className="text-[8px] font-black text-black tracking-tighter">MBB</span>
                             </div>
                             <div className="w-8 h-8 rounded-full bg-[#E3000F] border-2 border-white shadow-sm flex items-center justify-center z-20">
                               <span className="text-[7px] font-black text-white tracking-tighter">CIMB</span>
                             </div>
                             <div className="w-8 h-8 rounded-full bg-[#0067B1] border-2 border-white shadow-sm flex items-center justify-center z-10">
                               <span className="text-[8px] font-black text-white tracking-tighter">RHB</span>
                             </div>
                           </div>
                           
                           <div className="h-6 w-[1px] bg-gray-200"></div>
                           
                           {/* Custom FPX Logo Badge */}
                           <div className="bg-gradient-to-br from-red-600 to-red-700 text-white font-black italic px-3 py-1 rounded md:rounded-md text-sm md:text-base shadow-sm border border-red-800 tracking-widest">
                             FPX
                           </div>
                        </div>
                      </div>"""

if target in content:
    content = content.replace(target, replacement)
    with open('src/App.tsx', 'w') as f:
        f.write(content)
    print("Replaced text successfully.")
else:
    print("Target not found.")
