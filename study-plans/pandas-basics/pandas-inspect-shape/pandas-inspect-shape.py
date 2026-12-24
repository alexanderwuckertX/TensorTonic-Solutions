import pandas as pd
def inspect_dataframe(data: dict) -> dict:
    """
    Returns rows, cols, columns, dtypes, and total_values in a dictionary.
    """
    df = pd.DataFrame(data)

    col_names = df.columns.tolist()
    row_count = len(df.values)
    col_count = len(col_names)
    total_val = df.size 

    def assign_Key(df: pd.DataFrame):
        data = {}
        for name in df.columns.tolist():
            data[name] = str(df.dtypes[name])
        return data
       
    data_dict = {
        "rows": row_count,
        "cols": col_count,
        "columns": col_names,
        "dtypes": assign_Key(df),
        "total_values": total_val

    }
    
    return data_dict