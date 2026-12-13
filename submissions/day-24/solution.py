class CSVReport:
    def export(self): return "Exporting CSV report"
class PDFReport:
    def export(self): return "Exporting PDF report"
class Engine:
    def start(self): return "Engine started"
class Car:
    def __init__(self,engine): self.engine=engine
    def start(self): return self.engine.start()
