import pandas as pd

def get_fee(filepath):
    try:
        # Input Excel
        df = pd.read_excel(filepath)
        print('****** Starting Fees Subsheet ********')
        df.drop(index=0)

        # Fees Format
        df_fee = df[["Institute Name", "Program Name","Program Category","Region", "Intakes", "Tuition Fees", "Application Fee"]]
        df_fee.drop(index=0, inplace=True)
        #print(df_fee)
        df_fee[["DeadLine Date"]] = ""
        df_fee[["Deadline of the Fee or TAT to pay tuition fees (Mandatory to Provide)"]] = 10
        df_fee[['Required']] = "No"
        df_fee[['Intakes']] = "All"

        #df_fee[['Type of the Fee']] = ""
       # df_fee[['Sr No.']] = ''

        # Using Explode to Divide Intakes

        # split_column = 'Intakes'
        #
        # # Creating a new DataFrame by splitting the column and then using `explode`
        # try:
        #     df_fee = df_fee.assign(**{
        #         split_column: df_fee[split_column].str.split(',')
        #     }).explode(split_column)
        #
        #     # Resetting the index if you want a clean consecutive index
        #     df_fee = df_fee.reset_index(drop=True)
        #     df_fee.index = range(1, len(df_fee) + 1)
        # except:  ## If Intakes is in Date Format dd-mm-yyyy convert it to mm-yyyy
        #     # df_fee['Intakes'] = pd.to_datetime(df_fee['Intakes'])
        #     # df_fee['Intakes'] = df_fee['Intakes'].dt.strftime("%b-%Y")
        #     df_fee['Intakes'] = "All"
        #     df_fee = df_fee.assign(**{
        #         split_column: df_fee[split_column].str.split(',')
        #     }).explode(split_column)
        #
        #     # Resetting the index if you want a clean consecutive index
        #     df_fee = df_fee.reset_index(drop=True)
        #     df_fee.index = range(1, len(df_fee) + 1)

#############################################################################################
        # # Creating a new DataFrame by splitting the column and then using `explode`
        # df_fee = df_fee.assign(**{
        #     split_column: df_fee[split_column].str.split(',')
        # }).explode(split_column)
        #
        # # Resetting the index if you want a clean consecutive index
        # df_fee = df_fee.reset_index(drop=True)
        # df_fee.index = range(1, len(df_fee) + 1)

#############################################################################################


        df1 = df_fee[['Institute Name', 'Program Name', 'Region', 'Intakes', 'Tuition Fees', 'DeadLine Date',
                      'Deadline of the Fee or TAT to pay tuition fees (Mandatory to Provide)', 'Required'
                      ]].copy()

        df1['Type of the Fee'] = 'Tuition Fee'
        df1['Basis'] = "per year"
        #df1['Basis'] = input(str("Enter Tuition Fee Basis:-", ))
        #df1['Basis'] = "per credit hour"
        df1['Refundable (Yes or No)'] = 'Yes'
        df1 = df1.rename(columns={'Tuition Fees': 'Amount'})

        #########

        df2 = df_fee[['Institute Name', 'Program Name', 'Region', 'Intakes', "Application Fee", 'DeadLine Date',
                      'Deadline of the Fee or TAT to pay tuition fees (Mandatory to Provide)',  'Required']].copy()

        df2['Type of the Fee'] = 'Application Fee'
        df2['Basis'] = "one-time"
        df2['Refundable (Yes or No)'] = 'No'
        df2['Required'] = df_fee['Program Category'].apply(lambda x: 'Yes' if x == 'Online' else 'No')
        df2 = df2.rename(columns={'Application Fee': 'Amount'})

        # Filter out rows where 'Merged' is NaN

        df1 = df1.dropna(subset=['Amount'])
        df2 = df2.dropna(subset=['Amount'])
        concatenated_df = pd.concat([df1, df2]).sort_index(kind='merge').reset_index(drop=True)

        concatenated_df[['Sr No.']] = ''
        #concatenated_df[['Intake']] = "All"
        concatenated_df['Sr No.'] = concatenated_df['Sr No.'].index + 1

        # Columns Order
        desired_order = ["Sr No.", "Institute Name", "Name of the program", "Region", "Intake", "Type of the Fee", "Basis",
                         "Amount", "DeadLine Date", "Deadline of the Fee or TAT to pay tuition fees (Mandatory to Provide)",
                         'Refundable (Yes or No)',  'Required']

        concatenated_df = concatenated_df.rename(columns={'Program Name': 'Name of the program', 'Intakes': 'Intake'})
        concatenated_df = concatenated_df[desired_order]
        #concatenated_df['Amount'] = concatenated_df['Amount'].astype('int64')
        concatenated_df = concatenated_df.apply(lambda x: x.str.strip() if x.dtype == "object" else x)
        print("******** Creating Fees Dataframe Output *************")

        return concatenated_df

    except Exception as e:
        print(e)

