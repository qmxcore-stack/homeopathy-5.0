import re

with open('src/data.ts', 'r') as f:
    content = f.read()

updates = {
    '11': 'https://kitkecemasanhomeopathy.com/wp-content/uploads/2026/09/ChatGPT-Image-Sep-15-2026-03_01_17-PM.png',
    '12': 'https://kitkecemasanhomeopathy.com/wp-content/uploads/2026/09/ChatGPT-Image-Sep-15-2026-03_03_54-PM.png',
    '13': 'https://kitkecemasanhomeopathy.com/wp-content/uploads/2026/09/ChatGPT-Image-Sep-15-2026-03_08_20-PM.png',
    '14': 'https://kitkecemasanhomeopathy.com/wp-content/uploads/2026/09/ChatGPT-Image-Sep-15-2026-03_09_53-PM.png',
    '15': 'https://kitkecemasanhomeopathy.com/wp-content/uploads/2026/09/ChatGPT-Image-Sep-15-2026-03_11_38-PM.png',
    '16': 'https://kitkecemasanhomeopathy.com/wp-content/uploads/2026/09/ChatGPT-Image-Sep-15-2026-03_14_46-PM.png',
    '17': 'https://kitkecemasanhomeopathy.com/wp-content/uploads/2026/09/ChatGPT-Image-Sep-15-2026-03_16_29-PM.png'
}

for num, url in updates.items():
    # Regex to find the block for the specific module number and replace its image
    pattern = r'(number:\s*"'+num+r'",\s*image:\s*")[^"]+(")'
    content = re.sub(pattern, r'\g<1>' + url + r'\g<2>', content)

with open('src/data.ts', 'w') as f:
    f.write(content)

print("Updated data.ts")
