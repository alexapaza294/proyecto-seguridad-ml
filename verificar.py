import csv
import sys

with open(sys.argv[1], encoding="utf-8-sig", newline="") as archivo:
    filas = list(csv.DictReader(archivo))
esperados = {("M03","CVE-2024-3568"), ("M01","CVE-2026-11816"), ("M51","CVE-2026-23949")}
pares = [(f["modelo"], f["cve"]) for f in filas]
if set(pares) != esperados or len(pares) != len(esperados):
    sys.exit("Muestra de casos incompleta o duplicada")
abiertos = 0
for f in filas:
    cerrado = (f["estado"] == "evaluado" and f["alerta_A"] == "True"
               and f["alerta_B"] == "False" and f["funcion_A"] == f["funcion_B"] == "correcta"
               and bool(f["firma_bd"]))
    print(f["modelo"], f["cve"], "verificado" if cerrado else "revisión pendiente")
    abiertos += int(not cerrado)
sys.exit(int(abiertos > 0))
