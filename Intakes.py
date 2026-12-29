import pandas as pd
import os

def pair_elements(row):
    try:
        col1_elements = row['Intakes'].split(',')
        col2_elements = row['Intakes Start Date'].split(',')
        return list(zip(col1_elements, col2_elements))
    except:
        pass


def get_intakes(file_path):
    try:
        df = pd.read_excel(file_path)
        print("----> Starting Intakes Sheet Datafrane <-----")
        try:
            df['Intakes'] = pd.to_datetime(df['Intakes'])
            df['Intakes'] = df['Intakes'].dt.strftime("%b-%Y")
            df['Intakes Start Date'] = pd.to_datetime(df['Intakes Start Date'])
            df['Intakes Start Date'] = df['Intakes Start Date'].dt.strftime("%d-%b-%Y")
        except Exception as e:
            print(e)
        ######
        df.drop(index=0)  # To Drop First Row in DataFramea
        df_intake = df[["Institute Name", "Intakes", "Intakes Start Date", "Region", "Program Name"]]

        #

        df_intake.drop(index=0, inplace=True)
        df_intake['Pairs'] = df_intake.apply(pair_elements, axis=1)
        intakes = df_intake.explode('Pairs').reset_index(drop=True)
        intakes[['Column1_new', 'Column2_new']] = pd.DataFrame(intakes['Pairs'].tolist(), index=intakes.index)
        # result = result.drop(columns=['Pairs'])
        intakes = intakes.drop(columns=['Pairs', 'Intakes', 'Intakes Start Date'], axis=1)
        intakes = intakes.apply(lambda x: x.str.strip() if x.dtype == "object" else x)
        intakes = intakes.rename(columns={'Column1_new': "Intakes", 'Column2_new': "Intakes Start Date",
                                        "Program Name": 'Name of the program'})

        # Adding Intake Groups
        intakes['IntakeGroup'] = intakes['Intakes'].astype('category').cat.codes + 1
        # Addition of Columns in Specified Format
        intakes[['On-Shore Deadline', "Off-Shore Deadline", "Capacity (if any)",
                "Do you accept conditional application? Yes/No"]] = ""
        intakes[["Offer Letter TAT", "LOA TAT", "Receipt TAT"]] = 10
        intakes["Refund TAT"] = 30
        intakes['Status'] = "Open"
        desired_order = ['IntakeGroup', 'Institute Name', "Intakes", "Region", "Intakes Start Date",
                         "On-Shore Deadline", "Off-Shore Deadline", "Capacity (if any)", "Offer Letter TAT", "LOA TAT",
                         "Receipt TAT", "Refund TAT", "Do you accept conditional application? Yes/No",
                         "Name of the program", "Status"]
        # result = result['Intakes'].str().strip()
        # result = result.apply(lambda x: x.str.strip() if x.dtype == "object" else x)
        intakes = intakes[desired_order]
        intakes = intakes.rename(columns={"Intakes":'Intake', "Intakes Start Date":"Intake Start Date"})

        #result.to_excel("Intake.xlsx", index=False)
        print("Creating Intakes Dataframe Output")
        return intakes
    except:
        pass
