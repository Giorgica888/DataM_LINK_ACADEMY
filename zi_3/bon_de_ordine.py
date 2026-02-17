class Ordine:
    def __init__(self, lista_taskuri : list[(int, str)] = []):
        self.lista_taskuri = lista_taskuri
        self.length= len(lista_taskuri)
    
    def add_task(self, task : str):
        self.lista_taskuri.append((self.length + 1, task))
        self.length += 1

    def show_tasks(self):
        for i in self.lista_taskuri:
            print(i)


jurnal = Ordine([])
jurnal.add_task("spalat dinti")
jurnal.add_task("trezit")
jurnal.add_task("mers liceu")
jurnal.add_task("inotat")
jurnal.add_task("ora religie")
jurnal.add_task("fizica")

