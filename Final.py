import pandas as pd


def get_final(df_add):

    print("***** Creating Additional Reqs Sheet *****")

    df_final = pd.DataFrame()

    df_final['S. No.'] = range(1, len(df_add) + 1)

    df_final['Final Result'] = df_add['Result'].reset_index(drop=True)

    return df_final


# import pandas as pd
# from Additional_Requirements import get_additionalrequirements
#
# def get_final(file_path):
#     print("***** Creating Additional Reqs Sheet *****")
#
#     df_add = get_additionalrequirements(file_path)
#
#     df_final = pd.DataFrame()
#
#     df_final['S. No.'] = range(1, len(df_add) + 1)
#     df_final['Final Result'] = df_add['Result'].reset_index(drop=True)
#
#     return df_final

# def get_final(file_path):
#     df = pd.read_excel(file_path, engine="openpyxl")
#     print("***** Creating Additional Reqs Sheet ***** ")
#     #df.drop(index=0, inplace=True)
#
#     # Modifies
#     #df2 = get_additionalrequirements(file_path)
#     #print(df2.columns)
#
#     # Get dataframe from additional_requirements.py
#     df_add = get_additionalrequirements(file_path)
#
#     df_final = df[['Sr. No.']]
#     df_final['Final Result'] =  df_add['Result'].reset_index(drop=True)
#     #df_final['Final Result'] = ""
#     df_final = df_final.rename(columns = {'Sr. No.':'S. No.'})
#     df_final = df_final.reset_index(drop=True)
#     print(len(df_final))
#     df_final['S. No.'] = range(1, len(df_final)+1)
#     print(len(df_final))
#     #df_final['Final Result'] = df2['Result']
#
#     return df_final
#     #S. No.	Final Result


