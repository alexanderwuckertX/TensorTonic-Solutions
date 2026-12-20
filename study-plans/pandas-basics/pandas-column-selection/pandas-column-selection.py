import pandas as pd

def select_column(data: dict, column: str) -> dict:
    """
    Returns a dictionary with values as a list and length as an integer.
    """

    df = pd.DataFrame(data)
    sel_col_df = df[column]

    sel_col_dict = {
        "values": sel_col_df.values.tolist(),
        "length": len(sel_col_df.values)
        
    }

    return sel_col_dict
    
