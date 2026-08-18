#exc_type - Tipo da exceção que ocorreu (ou None se nenhuma exceção ocorreu)
#exc_value - Valor da exceção que ocorreu (ou None se nenhuma exceção ocorreu)
#traceback - Objeto de traceback da exceção que ocorreu (ou None se nenhuma exceção ocorreu)

class CasoBase:
    def __enter__(self):
        print("Entrando no contexto do caso base.")

    def __exit__(self, exc_type, exc_value, traceback):
        print("Saindo do contexto do caso base.")

with CasoBase() as something:
    print("Executando o caso base.")