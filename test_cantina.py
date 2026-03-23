from calculadora import calcular_total, validar_pedidos

def test_calcular_valor_itens():
    assert calcular_total (2,3) == 6

def test_erro_ao_calcular_valor_itens():
    assert calcular_total (2,4) == 6

def test_erro_ao_calcular_valor_itens():
    assert calcular_total (2,5) == 15

def test_multiplicacao_itens():
    assert validar_pedidos ("teste",2,4) == 8

def test_erro_multiplicacao_itens():
    assert validar_pedidos ("teste",5,4) == 25