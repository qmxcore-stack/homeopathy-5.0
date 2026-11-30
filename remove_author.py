with open('src/App.tsx', 'r') as f:
    content = f.read()

# I will find the bounds using specific string markers
import re
start_marker = r'      <section className="pb-8 md:pb-12 pt-4 md:pt-8 -mt-8 md:-mt-24 relative z-20 overflow-visible">'
end_marker = r'      </section>'

# Let's find all sections
pattern = re.compile(r'      <section className="pb-8 md:pb-12 pt-4 md:pt-8 -mt-8 md:-mt-24 relative z-20 overflow-visible">.*?</section>\n', re.DOTALL)
new_content = pattern.sub('', content, count=1)

if content != new_content:
    with open('src/App.tsx', 'w') as f:
        f.write(new_content)
    print("Section removed successfully.")
else:
    print("Could not find section.")

