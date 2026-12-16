"""Menempelkan model.json hasil train_model.py ke ecoroute_ai.html."""
import re

model = open('model.json', encoding='utf-8').read()
html = open('ecoroute_ai.html', encoding='utf-8').read()
html, n = re.subn(r'^const ML=.*;$', lambda m: 'const ML=' + model + ';', html, flags=re.M)
assert n == 1, 'baris const ML tidak ditemukan'
open('ecoroute_ai.html', 'w', encoding='utf-8').write(html)
print('Model berhasil ditempel ke ecoroute_ai.html')
