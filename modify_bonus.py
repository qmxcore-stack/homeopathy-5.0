with open('src/App.tsx', 'r') as f:
    content = f.read()

target1 = '<section className="py-12 md:py-20 bg-[#F7F9F7] relative flex justify-center">'
replacement1 = '<section className="pb-12 pt-4 md:pb-20 md:pt-4 bg-[#F7F9F7] relative flex justify-center -mt-8 md:-mt-12 z-20">'

target2 = """              <p className="text-[#3A3A3A] leading-relaxed text-sm max-w-sm mx-auto mb-10">
                Anda akan menerima 30 buah video penerangan eksklusif secara mendalam mengenai setiap jenis penawar yang disediakan. Setiap video ini dikendalikan dan diterangkan sendiri oleh <strong>Dr. (H) Suraya Ariffin</strong>, pakar yang berpengalaman, bagi memastikan anda benar-benar faham cara penggunaan serta manfaat setiap penawar secara optimum demi kesihatan yang lebih baik.
              </p>
              {/* Bottom Line */}"""

replacement2 = """              <p className="text-[#3A3A3A] leading-relaxed text-sm max-w-sm mx-auto mb-6">
                Anda akan menerima 30 buah video penerangan eksklusif secara mendalam mengenai setiap jenis penawar yang disediakan. Setiap video ini dikendalikan dan diterangkan sendiri oleh <strong>Dr. (H) Suraya Ariffin</strong>, pakar yang berpengalaman, bagi memastikan anda benar-benar faham cara penggunaan serta manfaat setiap penawar secara optimum demi kesihatan yang lebih baik.
              </p>
              <div className="flex items-center justify-center mb-8">
                 <img src="https://kitkecemasanhomeopathy.com/wp-content/uploads/2026/09/google_drive-logo_brandlogos.net_zrexb-1.png" alt="Google Drive" className="h-6 md:h-8 object-contain opacity-80 grayscale mix-blend-multiply" />
              </div>
              {/* Bottom Line */}"""

content = content.replace(target1, replacement1)
content = content.replace(target2, replacement2)

with open('src/App.tsx', 'w') as f:
    f.write(content)
print("Modified bonus section")
