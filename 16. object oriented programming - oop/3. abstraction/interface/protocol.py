from typing import Protocol
class Exporter(Protocol):
    def export(self, data: str) -> str:
        ...
class PDFExporter:
    def export(self, data: str) -> str:
        return f"PDF report: {data}"
class CSVExporter:
    def export(self, data: str) -> str:
        return f"CSV report: {data}"
def create_report(exporter: Exporter, data: str):
    print(exporter.export(data))
create_report(PDFExporter(), "Sales Data")
create_report(CSVExporter(), "Customer Data")