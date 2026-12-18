import pandas as pd

def create_dataframe(data: dict) -> dict:
    """
    Returns a dictionary with data, shape [rows, columns], and ordered column names.
    """
    dataframe = pd.DataFrame(data)
    
    data_dict = {
        "data": dataframe.to_dict("list"),
        "shape": dataframe.shape,
        "columns": list(dataframe.to_dict().keys())
        
    }
    return data_dict

create_dataframe({'apple': [100, 120], 'banana': [200, 340]})