import re

with open('src/App.tsx', 'r') as f:
    content = f.read()

start_2 = "{/* 2. PAIN POINT - NEW DESIGN */}"
start_3 = "{/* 3. APA YANG ANDA AKAN PELAJARI (17 Modul) */}"
start_4 = "{/* 4. HIGHLIGHT BESAR - BUKAN SEKADAR EBOOK */}"

idx_2 = content.find(start_2)
idx_3 = content.find(start_3)
idx_4 = content.find(start_4)

if idx_2 != -1 and idx_3 != -1 and idx_4 != -1:
    section_2 = content[idx_2:idx_3]
    section_3 = content[idx_3:idx_4]
    
    # Construct new content: everything before 2 + section 3 + section 2 + everything from 4 onwards
    new_content = content[:idx_2] + section_3 + section_2 + content[idx_4:]
    
    with open('src/App.tsx', 'w') as f:
        f.write(new_content)
    print("Successfully swapped sections 2 and 3.")
else:
    print("Could not find section markers.")
    print("idx_2:", idx_2, "idx_3:", idx_3, "idx_4:", idx_4)
