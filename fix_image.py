import re

with open('src/App.tsx', 'r') as f:
    content = f.read()

target = """            {modules.map((mod, index) => {
              const images = [
                "https://images.unsplash.com/photo-1608222351212-18fe0ec7b13b?q=80&w=500&auto=format&fit=crop",
                "https://images.unsplash.com/photo-1595133642398-e4b2d35272a2?q=80&w=500&auto=format&fit=crop",
                "https://images.unsplash.com/photo-1512069772995-ec65ed45afd6?q=80&w=500&auto=format&fit=crop",
                "https://images.unsplash.com/photo-1584308666744-24d5c474f2ae?q=80&w=500&auto=format&fit=crop"
              ];
              const imgSrc = images[index % images.length];

              return ("""

replacement = """            {modules.map((mod, index) => {
              // Read from data.ts or fallback to a placeholder if undefined
              const imgSrc = (mod as any).image || "https://images.unsplash.com/photo-1608222351212-18fe0ec7b13b?q=80&w=500&auto=format&fit=crop";

              return ("""

if target in content:
    new_content = content.replace(target, replacement)
    with open('src/App.tsx', 'w') as f:
        f.write(new_content)
    print("Successfully replaced.")
else:
    print("Target not found.")

