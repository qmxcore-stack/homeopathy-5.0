import re

with open('src/data.ts', 'r') as f:
    content = f.read()

images = [
    "https://kitkecemasanhomeopathy.com/wp-content/uploads/2026/09/Gemini_Generated_Image_6aarhk6aarhk6aar.png",
    "https://kitkecemasanhomeopathy.com/wp-content/uploads/2026/09/ChatGPT-Image-Sep-15-2026-01_00_23-PM.png",
    "https://kitkecemasanhomeopathy.com/wp-content/uploads/2026/09/ChatGPT-Image-Sep-15-2026-01_06_18-PM-1.png",
    "https://kitkecemasanhomeopathy.com/wp-content/uploads/2026/09/896bb0f3-eab1-4352-b11e-786e10c3d93c.jpeg",
    "https://kitkecemasanhomeopathy.com/wp-content/uploads/2026/09/ChatGPT-Image-Sep-15-2026-01_14_07-PM.png",
    "https://kitkecemasanhomeopathy.com/wp-content/uploads/2026/09/ChatGPT-Image-Sep-15-2026-01_11_12-PM.png",
    "https://kitkecemasanhomeopathy.com/wp-content/uploads/2026/09/ChatGPT-Image-Sep-15-2026-01_19_18-PM.png",
    "https://kitkecemasanhomeopathy.com/wp-content/uploads/2026/09/cdbb10e3-01a3-45ae-ac7e-1a5e7483a379.png",
    "https://kitkecemasanhomeopathy.com/wp-content/uploads/2026/09/ChatGPT-Image-Sep-15-2026-01_23_08-PM.png",
    "https://kitkecemasanhomeopathy.com/wp-content/uploads/2026/09/ChatGPT-Image-Sep-15-2026-01_27_14-PM.png"
]

# We need to inject image: "URL" into each module.
# Let's do it with a simple replacement loop.
for i in range(17):
    num_str = f'number: "{str(i+1).zfill(2)}"'
    img_url = images[i] if i < len(images) else images[i % len(images)]
    replace_str = f'{num_str},\n    image: "{img_url}"'
    content = content.replace(num_str, replace_str)

with open('src/data.ts', 'w') as f:
    f.write(content)
print("Updated data.ts")
