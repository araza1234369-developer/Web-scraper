import pandas as pd
from pathlib import Path
import os
import openpyxl
from loguru import logger

class DataExporter:

    def export_to_xlsx(self , clean_data : list[dict]):

        df = pd.DataFrame(clean_data)

        xlsx_file_path = Path(r"D:\exported_scraper_data\DAAD_programs.xlsx")

        try:
            xlsx_file_path.parent.mkdir(parents = True , exist_ok = True)
            df.to_excel(xlsx_file_path , index = False)
            logger.success(f"File created successfully and data exported.")
            os.startfile(xlsx_file_path)

        except(PermissionError , FileNotFoundError , OSError) as error:
            logger.info(f"Export error : {error}")