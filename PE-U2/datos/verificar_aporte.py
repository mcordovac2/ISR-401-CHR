"""Comprueba las matrices y los archivos entregados, sin escribir cambios."""
from pathlib import Path
from collections import Counter
import csv
import hashlib
import re

BASE = Path(__file__).resolve().parents[1]

def leer(nombre):
    with (BASE / 'datos' / nombre).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))

def exigir(condicion, mensaje):
    if not condicion:
        raise ValueError(mensaje)

def main():
    requisitos = leer('requisitos_candidatos.csv')
    ids = {r['ID'] for r in requisitos}
    exigir(len(requisitos) == len(ids) == 47, 'Catálogo incompleto o IDs repetidos.')
    exigir(Counter(r['Prioridad MoSCoW'] for r in requisitos) ==
           Counter(Must=18, Should=21, Could=8), 'Distribución MoSCoW distinta.')
    por_id = {r['ID']: r for r in requisitos}
    prioridades = leer('priorizacion_moscow.csv')
    exigir(len(prioridades) == 47 and {r['ID'] for r in prioridades} == ids,
           'La matriz MoSCoW difiere del catálogo.')
    for r in prioridades:
        exigir(all(r[k] == por_id[r['ID']][k] for k in r), 'Prioridad o justificación diferente.')
    for nombre in ['requisitos_candidatos', 'priorizacion_moscow']:
        texto = (BASE / 'resultados' / (nombre + '.tex')).read_text()
        exigir(set(re.findall(r'\\textbf\{((?:RF|RNF|RES|RD)-\d+)\}', texto)) == ids,
               f'Los IDs del documento {nombre} difieren del catálogo.')
    for nombre, campo in [('conflictos_requisitos.csv', 'Requisitos relacionados'),
                           ('correspondencia_modelo.csv', 'Requisitos relacionados'),
                           ('comparacion_kano_moscow.csv', 'Requisitos'),
                           ('trazabilidad_cuestionario.csv', 'Requisitos consolidados')]:
        for r in leer(nombre):
            referencias = set(re.findall(r'(?:RF|RNF|RES|RD)-\d+', r[campo]))
            exigir(bool(referencias) and referencias <= ids, f'Referencia desconocida en {nombre}.')
    exigir(len(leer('trazabilidad_cuestionario.csv')) == 12, 'Faltan decisiones del cuestionario.')
    for linea in (BASE / 'MANIFIESTO_APORTE.sha256').read_text().splitlines():
        huella, nombre = linea.split('  ', 1)
        ruta = (BASE / nombre).resolve()
        exigir(ruta.is_relative_to(BASE.resolve()), 'Ruta ajena al aporte.')
        exigir(hashlib.sha256(ruta.read_bytes()).hexdigest() == huella,
               f'Integridad diferente: {nombre}')
    print('OK: 47 candidatos, distribución MoSCoW, referencias y huellas del aporte.')

if __name__ == '__main__':
    main()
