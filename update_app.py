import re

with open('src/App.tsx', 'r') as f:
    content = f.read()

# Add state
state_code = """  const [timeLeft, setTimeLeft] = useState(2 * 24 * 60 * 60);
  const [expandedModule, setExpandedModule] = useState<string | null>(null);"""

content = content.replace("  const [timeLeft, setTimeLeft] = useState(2 * 24 * 60 * 60);", state_code)

with open('src/App.tsx', 'w') as f:
    f.write(content)
print("Updated state.")
