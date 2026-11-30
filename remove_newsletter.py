import re

with open('src/App.tsx', 'r') as f:
    content = f.read()

# 1. Remove state
content = re.sub(r"  const \[showNewsletter, setShowNewsletter\] = useState\(false\);\n", "", content)
content = re.sub(r"  const \[newsletterEmail, setNewsletterEmail\] = useState\(''\);\n", "", content)
content = re.sub(r"  const \[isNewsletterSubmitted, setIsNewsletterSubmitted\] = useState\(false\);\n", "", content)

# 2. Remove the newsletter popup effect
effect_regex = r"  useEffect\(\(\) => \{\n    const hasSeenNewsletter = sessionStorage\.getItem\('hasSeenNewsletter'\);\n    if \(!hasSeenNewsletter\) \{\n      const timer = setTimeout\(\(\) => \{\n        setShowNewsletter\(true\);\n        sessionStorage\.setItem\('hasSeenNewsletter', 'true'\);\n      \}, 5000\);\n      return \(\) => clearTimeout\(timer\);\n    \}\n  \}, \[\]\);\n"
content = re.sub(effect_regex, "", content)

# 3. Remove handleNewsletterSubmit
submit_regex = r"  const handleNewsletterSubmit = \(e: React\.FormEvent\) => \{\n    e\.preventDefault\(\);\n    if \(newsletterEmail\) \{\n      setIsNewsletterSubmitted\(true\);\n      setTimeout\(\(\) => setShowNewsletter\(false\), 3000\);\n    \}\n  \};\n"
content = re.sub(submit_regex, "", content)

# 4. Remove the Newsletter JSX
jsx_start = "{/* Newsletter Popup Modal */}"
jsx_end = "      </AnimatePresence>"
idx_start = content.find(jsx_start)
idx_end = content.find(jsx_end)

if idx_start != -1 and idx_end != -1:
    content = content[:idx_start] + content[idx_end + len(jsx_end) + 1:]
    print("JSX removed.")
else:
    print("JSX not found.", idx_start, idx_end)

with open('src/App.tsx', 'w') as f:
    f.write(content)
