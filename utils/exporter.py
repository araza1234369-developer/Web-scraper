# Data Exporter class

# Import modules
import pandas as pd                 
from pathlib import Path
import os
import openpyxl
from loguru import logger

# Declare class (Exports data to Excel file)
class DataExporter:

    # Define function (Takes a list of dictionaries and exports data to excel file)
    def export_to_xlsx(self , valid_data : list[dict]):

        df = pd.DataFrame(valid_data)                    # Create a dataframe

        xlsx_file_path = Path(r"D:\exported_scraper_data\DAAD_programs.xlsx")      # Define file path

        # Create file and export data
        try:
            xlsx_file_path.parent.mkdir(parents = True , exist_ok = True)
            df.to_excel(xlsx_file_path , index = False)
            logger.success(f"Exporter : File created successfully and data exported.")    # Show success log
            os.startfile(xlsx_file_path)

        except(PermissionError , FileNotFoundError , OSError) as error:        # Handle exceptions
            logger.info(f"Export error : {error}")                             # Show error log