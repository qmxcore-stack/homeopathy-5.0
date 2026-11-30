with open('src/App.tsx', 'r') as f:
    content = f.read()

target = """        <div className="absolute bottom-[8%] md:bottom-[10%] left-0 w-full flex justify-center px-4 md:px-6 z-30">
           <button onClick={(e) => { 
             e.preventDefault(); 
             document.getElementById('harga')?.scrollIntoView({ behavior: 'smooth' }); 
           }} className="w-fit min-w-[280px] md:min-w-[340px] flex items-center justify-between p-1.5 pl-5 md:pl-6 bg-gradient-to-r from-[#0d2a1b] to-[#02130a] text-white rounded-full shadow-2xl hover:-translate-y-1 transition-all duration-300 border border-[#C69024] group">"""

replacement = """        <div className="absolute bottom-[8%] md:bottom-[10%] left-0 w-full flex justify-center px-4 md:px-6 z-30">
           <button onClick={(e) => { 
             e.preventDefault(); 
             document.getElementById('harga')?.scrollIntoView({ behavior: 'smooth' }); 
           }} className="w-fit min-w-[280px] md:min-w-[340px] flex items-center justify-between p-1.5 pl-5 md:pl-6 bg-gradient-to-r from-[#0d2a1b]/70 to-[#02130a]/70 backdrop-blur-md text-white rounded-full shadow-[0_8px_32px_rgba(0,0,0,0.3)] hover:from-[#0d2a1b]/80 hover:to-[#02130a]/80 hover:-translate-y-1 transition-all duration-300 border border-[#C69024]/60 group relative overflow-hidden">
             {/* Glassmorphism reflection highlight */}
             <div className="absolute top-0 left-0 w-full h-[1px] bg-gradient-to-r from-transparent via-white/30 to-transparent"></div>"""

if target in content:
    content = content.replace(target, replacement)
    with open('src/App.tsx', 'w') as f:
        f.write(content)
    print("Glass effect added")
else:
    print("Target not found")
