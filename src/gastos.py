import json
import os

ARQUIVO = "gastos.json"

def carregar():
    if not os.path.exists(ARQUIVO):
        return []
    with open(ARQUIVO, "r") as f:
        return json.load(f)

def salvar(gastos):
    with open(ARQUIVO, "w") as f:
        json.dump(gastos, f, indent=2)

def adicionar(valor, descricao):
    if valor <= 0:
        raise ValueError("Valor inválido")
    gastos = carregar()
    gastos.append({"valor": valor, "descricao": descricao})
    salvar(gastos)

def listar():
    return carregar()

def total():
    return sum(g["valor"] for g in carregar())