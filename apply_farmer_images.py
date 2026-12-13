import re

# Read the base64 data
farmers_b64 = {}
with open(r'C:\Users\User\Desktop\Prova_Work\farmers_b64.txt', 'r') as f:
    content = f.read()
    for i in range(5):
        match = re.search(rf'FARMER_{i}:([A-Za-z0-9+/=]+)', content, re.DOTALL)
        if match:
            farmers_b64[i] = match.group(1).strip()

# Map to farmer keys
farmer_mapping = {
    'moong': 0,
    'millet': 1,
    'quinoa': 2,
    'spinach': 3,
    'tomato': 4
}

# Read HTML
with open(r'C:\Users\User\Desktop\Prova_Work\index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Create the AI_FARMERS object
js_addition = f'''
var AI_FARMERS = {{
  moong: 'data:image/png;base64,{farmers_b64[0]}',
  millet: 'data:image/png;base64,{farmers_b64[1]}',
  quinoa: 'data:image/png;base64,{farmers_b64[2]}',
  spinach: 'data:image/png;base64,{farmers_b64[3]}',
  tomato: 'data:image/png;base64,{farmers_b64[4]}'
}};
'''

# Insert before bind function
html = html.replace('function bind(key)', js_addition + '\nfunction bind(key)')

# Update photo rendering logic
old_code = "(P[L[sel]]?'<img alt=\"Farmer photo\" src=\"'+P[L[sel]]+'\">':d.a)"
new_code = "(P[L[sel]]?'<img alt=\"Farmer photo\" src=\"'+P[L[sel]]+'\">':AI_FARMERS[L[sel]]?'<img alt=\"Farmer photo\" src=\"'+AI_FARMERS[L[sel]]+'\">':d.a)"

html = html.replace(old_code, new_code)

# Write
with open(r'C:\Users\User\Desktop\Prova_Work\index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print('Successfully updated HTML with AI farmer portraits')
