import re

with open('src/App.tsx', 'r') as f:
    content = f.read()

# Replace prices
content = content.replace('<span className="line-through">RM 199.00</span>', '<span className="line-through">RM 780.00</span>')
content = content.replace('<span>- RM 100.00</span>', '<span>- RM 381.00</span>')
content = content.replace('<span className="font-bold text-2xl text-[#143424]">RM 99.00</span>', '<span className="font-bold text-2xl text-[#143424]">RM 399.00</span>')
content = content.replace("melengkapkan pembayaran RM 99.00');", "melengkapkan pembayaran RM 399.00');")
content = content.replace("SAHKAN & BAYAR RM 99.00", "SAHKAN & BAYAR RM 399.00")

with open('src/App.tsx', 'w') as f:
    f.write(content)

print("Prices updated successfully.")
