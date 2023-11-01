
**main.py**
```python
dados = [
    {'nome': 'Ana', 'salario': 3500},
    {'nome': 'Bruno', 'salario': None},
    {'nome': 'Carla', 'salario': 4200},
    {'nome': 'Daniel', 'salario': None}
]

salarios = [d['salario'] for d in dados if d['salario'] is not None]
media = sum(salarios) / len(salarios)

for funcionario in dados:
    if funcionario['salario'] is None:
        funcionario['salario'] = media

print('Dados após preenchimento:')
for f in dados:
    print(f)