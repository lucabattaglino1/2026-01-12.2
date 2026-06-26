import flet as ft


class Controller:
    def __init__(self, view, model):
        # the view, with the graphical elements of the UI
        self._view = view
        # the model, which implements the logic of the program and holds the data
        self._model = model

    def fillDDAnno1(self):
        anni = self._model.getYears()
        for a in anni:
            self._view._ddAnno1.options.append(ft.dropdown.Option(str(a)))
        self._view.update_page()

    def fillDDAnno2(self):
        anni = self._model.getYears()
        for a in anni:
            self._view._ddAnno2.options.append(ft.dropdown.Option(str(a)))
        self._view.update_page()

    def handleCreaGrafo(self, e):

        anno1 = self._view._ddAnno1.value
        anno2 = self._view._ddAnno2.value

        if anno1 is None:
            self._view.create_alert("Seleziona un valore")
            return

        if anno2 is None:
            self._view.create_alert("Seleziona un valore")
            return

        self._model.buildGraph(anno1, anno2)

        # pulisco la lista risultati
        self._view.txt_result.controls.clear()

        # stampo le info
        self._view.txt_result.controls.append(ft.Text("Grafo correttamente creato."))
        self._view.txt_result.controls.append(
            ft.Text(f"Il grafo ha {self._model.getNumNodes()} nodi e {self._model.getNumEdges()} archi."))

        self._view.update_page()

    def handleDettagli(self, e):

        self._view.txt_result.controls.append(ft.Text("Archi di peso maggiore:"))
        for a1, a2, peso in self._model.getTopArchi():
            self._view.txt_result.controls.append(ft.Text(f"{a1.name} -> {a2.name} ({peso} piloti condivisi)"))

        self._view.txt_result.controls.append(
            ft.Text(f"Il grafo ha {self._model.getComponentiConnesse()} componenti connesse."))

        self._view.txt_result.controls.append(ft.Text("Componente connessa più grande:"))
        for nodo, grado in self._model.getLargestComponent():
            self._view.txt_result.controls.append(ft.Text(f"{nodo.name} - grado: {grado}"))
        self._view.update_page()

    def handleCerca(self, e):
        pass

