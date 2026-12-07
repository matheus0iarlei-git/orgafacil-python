from sistema import SistemaOrcamentos
from interface.app import Aplicacao

sistema = SistemaOrcamentos()

app = Aplicacao(sistema)
app.mainloop()