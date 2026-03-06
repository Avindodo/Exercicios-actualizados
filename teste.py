#!/usr/bin/env python3
import subprocess

saida = subprocess.getoutput("date")
mostrar = subprocess.getoutput(["cat","-n"])

print(mostrar)
print(saida)

