import re

with open('src/App.tsx', 'r') as f:
    content = f.read()

marker_1_5 = "{/* 1.5 PENGENALAN PENULIS */}"
marker_3 = "{/* 3. APA YANG ANDA AKAN PELAJARI (17 Modul) */}"
marker_2 = "{/* 2. PAIN POINT - NEW DESIGN */}"

idx_1_5 = content.find(marker_1_5)
idx_3 = content.find(marker_3)
idx_2 = content.find(marker_2)

if idx_1_5 != -1 and idx_3 != -1 and idx_2 != -1:
    section_1_5_to_3 = content[idx_1_5:idx_3]
    section_3 = content[idx_3:idx_2]
    
    # New order: content before 1.5 + section 3 + section 1.5 to 3 + from 2 onwards
    new_content = content[:idx_1_5] + section_3 + section_1_5_to_3 + content[idx_2:]
    
    with open('src/App.tsx', 'w') as f:
        f.write(new_content)
    print("Successfully moved section 3 above section 1.5.")
else:
    print("Could not find section markers.")
