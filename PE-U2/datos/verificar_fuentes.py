"""Verifica los conteos empleados en la consolidación sin modificar los CSV fuente.
Uso desde PE-U2: python datos/verificar_fuentes.py
"""
from pathlib import Path
import csv
import json
import hashlib
from collections import Counter

BASE = Path(__file__).resolve().parent

def leer(nombre):
    with (BASE / nombre).open(encoding='utf-8-sig', newline='') as archivo:
        return list(csv.DictReader(archivo))

def main():
    cuestionario = leer('respuestas_cuestionario.csv')
    consentimiento = next(c for c in cuestionario[0] if c.startswith('C01.'))
    experiencia = next(c for c in cuestionario[0] if c.startswith('C02.'))
    cuestionario = [r for r in cuestionario if r[consentimiento].strip().lower().startswith('s')]
    experimentados = [r for r in cuestionario if not r[experiencia].startswith('No tengo')]
    kano = leer('respuestas_kano.csv')
    opciones = ['Me gusta', 'Es lo que espero', 'Me da igual', 'Puedo tolerarlo', 'No me gusta']
    matriz = ['QAAAO', 'RIIIM', 'RIIIM', 'RIIIM', 'RRRRQ']
    calculos = []
    for indice in range(1, 7):
        funcional = next(c for c in kano[0] if c.startswith(f'F{indice}-F.'))
        disfuncional = next(c for c in kano[0] if c.startswith(f'F{indice}-D.'))
        conteo = Counter(matriz[opciones.index(r[funcional].strip())][opciones.index(r[disfuncional].strip())] for r in kano)
        maximo = max(conteo.values())
        ganadoras = [c for c in 'MOAIRQ' if conteo[c] == maximo]
        denominador = sum(conteo[c] for c in 'MOAI')
        calculos.append({'ID': f'F{indice}', **{c: conteo[c] for c in 'MOAIRQ'},
                         'categoria': ganadoras[0], 'empate': '/'.join(ganadoras),
                         'CS_mas': round((conteo['A'] + conteo['O']) / denominador, 4),
                         'CS_menos': round(-(conteo['O'] + conteo['M']) / denominador, 4)})
    esperado = json.loads((BASE / 'verificacion_fuentes.json').read_text(encoding='utf-8'))
    for nombre, huella in esperado['sha256_fuentes'].items():
        if hashlib.sha256((BASE / nombre).read_bytes()).hexdigest() != huella:
            raise ValueError(f'La fuente {nombre} cambió. Recalcular y revisar antes de publicar.')
    assert len(cuestionario) == esperado['cuestionario_registros']
    assert len(experimentados) == esperado['cuestionario_experiencia']
    assert len(kano) == esperado['kano_registros']
    assert calculos == esperado['kano'], 'Los cálculos Kano difieren de la versión documentada.'
    for codigo, opciones_esperadas in esperado['frecuencias'].items():
        columna = next(c for c in cuestionario[0] if c.startswith(codigo + '.'))
        opciones_observadas = {v for r in cuestionario for v in r[columna].split(', ') if v}
        assert opciones_observadas == set(opciones_esperadas)
        for opcion, resumen in opciones_esperadas.items():
            filas = [r for r in cuestionario if opcion in set(r[columna].split(', '))]
            filas_exp = [r for r in experimentados if opcion in set(r[columna].split(', '))]
            assert len(filas) == resumen['total']
            assert len(filas_exp) == resumen['experiencia']
            assert ['CU-' + r['id'] for r in filas] == resumen['registros']
    print(f'Cuestionario: {len(cuestionario)} registros, {len(experimentados)} con experiencia o búsqueda.')
    print(f'Kano: {len(kano)} registros. Frecuencias y coeficientes coinciden.')
    print('Menciones C05, C07, C10 y C13 verificadas contra los registros fuente.')
    for fila in calculos:
        print(fila['ID'], fila['empate'], fila['CS_mas'], fila['CS_menos'])

if __name__ == '__main__':
    main()
