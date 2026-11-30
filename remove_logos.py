import re

with open('src/App.tsx', 'r') as f:
    content = f.read()

target = """                        <div className="flex items-center gap-3">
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
                        </div>"""

if target in content:
    content = content.replace(target, "")
    with open('src/App.tsx', 'w') as f:
        f.write(content)
    print("Logos removed successfully.")
else:
    print("Target not found.")

