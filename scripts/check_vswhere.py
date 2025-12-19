from pathlib import Path
p = Path('logs/install_output.txt')
text = p.read_text('latin-1')
print('vswhere.exe' in text.lower())
