import pandas as pd
import os

def get_docs(file_path):  # df -> Input File
    try:
        df = pd.read_excel(file_path)
        print('****** Starting Documents Subsheet ********')
        # data = pd.read_excel('ProgramSheet_University of Alabama at Birmingham.xlsx')
        df.drop(index=0, inplace=True)  # To Drop First Row in DataFrame
        df = df[['Sr. No.', 'Institute Name', "Program Name", "Mandatory Documents", "Unnamed: 76"]]
        df_cleaned = df.dropna(subset=None, how='any', inplace=False)
        df_cleaned = df_cleaned.rename(columns={'Unnamed: 76': "Mandatory Documents", "Mandatory Documents": "Region", 'Sr. No.':'S. No.'})
        # df_cleaned.head()
        # Assume 'ColumnToSplit' is the column with comma-separated values
        split_column = 'Mandatory Documents'

        # Creating a new DataFrame by splitting the column and then using `explode`
        df_split = df_cleaned.assign(**{
            split_column: df_cleaned[split_column].str.split(',')
        }).explode(split_column)

        # Resetting the index if you want a clean consecutive index
        df_split = df_split.reset_index(drop=True)
        df_split = df_split.apply(lambda x: x.str.strip() if x.dtype == "object" else x)
        #df_split.index = range(1, len(df_split) + 1)

        df_split['S. No.'] = df_split['S. No.'].index+1
        # df_split.to_excel("Outputfile2.xlsx", index=True)

        df_split = df_split.rename(columns={'Mandatory Documents':"Documents"})

        print("******* Creating Documents Dataframe Output ***********")

        return df_split

    except Exception as e:
        print(e)
