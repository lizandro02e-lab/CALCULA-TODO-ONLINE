#!/bin/bash
# Genera el sitio en los 5 idiomas dentro de la carpeta "sitio"
set -e
for l in es en pt fr de; do python3 generar.py $l; done
