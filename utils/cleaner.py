import re

class DataCleaner:

    def clean_text(self , value : str) -> str | None:

        if not isinstance(value , str):
            return value

        value = value.strip()
        value = re.sub(r"\s+" , " " , value)

        if not value:
            return None

        return value


    def clean_record(self , record : dict) -> dict:

        cleaned_record = {}

        for key , value in record.items():
            
            if isinstance(value , str):
                cleaned_record[key] = self.clean_text(value)

            else:
                cleaned_record[key] = value

        return cleaned_record

    def clean_data(self , records : list[dict]) -> dict[list]:

        cleaned_records = []
        seen_ids = set()

        for record in records:

            cleaned_record = self.clean_record(record)
            id = cleaned_record.get("id")

            if id is not None:
                if id in seen_ids:
                    continue

            seen_ids = id
            cleaned_records.append(cleaned_record)

        return cleaned_records

