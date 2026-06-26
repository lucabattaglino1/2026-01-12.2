# tstModel.py
from model.model import Model

mdl = Model()
mdl.buildGraph(2014, 2016)
print(f"Nodi: {mdl.getNumNodes()}")
print(f"Archi: {mdl.getNumEdges()}")
