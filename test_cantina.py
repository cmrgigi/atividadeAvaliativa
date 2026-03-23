from calculadora import calcular_total, validar_pedidos

def test_calcular_valor_itens():
    assert calcular_total (2,3) == 6

def test_erro_ao_calcular_valor_itens():
    assert calcular_total (2,4) == 6

def test_item_vazio():
    assert validar_pedidos ("teste",2,4) == 8