from gastos import adicionar, listar, total

def test_adicionar():
    adicionar(10, "teste")
    gastos = listar()
    assert gastos[-1]["valor"] == 10

def test_total():
    adicionar(20, "teste2")
    assert total() >= 20