import os

LINE = "SOL closes tomorrow at $61.50 as the Solana Foundation's post-quantum working group ends a 13% weekly quantum-fear selloff and shorts cover at the $60 floor."

# The gate allows 1-160 characters of UTF-8 text; fail loudly if the line ever breaks it.
assert 1 <= len(LINE) <= 160, len(LINE)

d = os.environ.get('MAKEFUN_OUTPUT_DIR') or '/output'
os.makedirs(d, exist_ok=True)
open(d + '/entry.txt', 'w').write(LINE)
