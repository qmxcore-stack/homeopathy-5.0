import re

with open('src/App.tsx', 'r') as f:
    content = f.read()

# Define the markers and the next section to find the end
sections_to_remove = [
    ("{/* 2. PAIN POINT - NEW DESIGN */}", "{/* 4. HIGHLIGHT BESAR - BUKAN SEKADAR EBOOK */}"),
    ("{/* 4. HIGHLIGHT BESAR - BUKAN SEKADAR EBOOK */}", "{/* 5. SIAPA YANG SESUAI? */}"),
    ("{/* 5. SIAPA YANG SESUAI? */}", "{/* 9. FINAL CTA (Moved up) */}"),
    ("{/* 9. FINAL CTA (Moved up) */}", "{/* 8. HARGA (Tawaran Istimewa - Image Based with Real Button) */}")
]

# Since they are contiguous, we can actually just find the start of 2. PAIN POINT and the start of 8. HARGA, and remove everything in between!
idx_start = content.find("{/* 2. PAIN POINT - NEW DESIGN */}")
idx_end = content.find("{/* 8. HARGA (Tawaran Istimewa - Image Based with Real Button) */}")

if idx_start != -1 and idx_end != -1:
    new_content = content[:idx_start] + content[idx_end:]
    with open('src/App.tsx', 'w') as f:
        f.write(new_content)
    print("Successfully removed sections 2, 4, 5, and 9.")
else:
    print("Markers not found.")
    print("idx_start:", idx_start, "idx_end:", idx_end)

