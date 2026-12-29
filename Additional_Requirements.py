import pandas as pd

def get_additionalrequirements(file_path):
    try:
        df = pd.read_excel(file_path, engine="openpyxl")
        df = df.rename(columns=lambda x: x.strip())
        print('****** Starting Formula Add. Requirement Sheet Subsheet ********')

        #df.drop(index=0, inplace=True)
        #df.drop(index=0)

        #df = df.iloc[1:].reset_index(drop=True)

        df_add = df[['Sr. No.', "Institute Name" , "Program Name", "Region", 'Unnamed: 74']]
        df_add.drop(index=0, inplace=True)  # To Drop First Row in DataFramea
        df_add["DB_Code"] = "insert into Script_additional_req(institutionid,programname,Region,AdditionalReq) values"

        # df_add['Institution_ID'] = int(input("Enter Institution ID: "))
        # df_add['Result'] = """
        # =CONCATENATE(G2,"(",{B2},",","'",D2,"'",",","'",E2,"'",",","'<p>",F2,"</p>","'",")")
        # """
        #df_add['Institution_ID'] = int(input("Enter Institution ID: "))
        # df_add['Result'] = df_add.apply(
        #     lambda row: f'''=CONCATENATE(G{row.name + 2},"(",{row["Institution_ID"]},",","'","{row["Program Name"]}","'",",","'","{row["Region"]}","'",",","'<p>","{row["Unnamed: 74"]}","</p>'",")")''',
        #     axis=1
        # )

        # **** Updated *****
        df_add['Institution_ID'] = int(input("Enter Institution ID: "))
        df_add['Result'] = df_add.apply(
            lambda row: (
                f"{row['DB_Code']}"
                f"({row['Institution_ID']},"
                f"'{row['Program Name']}',"
                f"'{row['Region']}',"
                f"'<p>{row['Unnamed: 74']}</p>')"
            ),
            axis=1
        )

        desired_order = ['Sr. No.', "Institution_ID", "Institute Name" , "Program Name", "Region", 'Unnamed: 74', "DB_Code", "Result"]
        df_add = df_add[desired_order]
        df_add = df_add.rename(columns = {'Unnamed: 74':'Additional Requirement ', "Sr. No.":"S. No."})

        print("******** Creating Formula Add. Requirement Sheet Dataframe Output ********** ")
        return df_add
    except Exception as e:
        print(e)