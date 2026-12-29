import pandas as pd
import os
import sys

def get_programdetails(file_path):
    try:
        df = pd.read_excel(file_path)
        df = df.rename(columns=lambda x: x.strip())
        #print(len(df.columns))

        df['Program Name'] = df['Program Name'].str.strip()  # Removes leading and trailing spaces

        # CHECK if there are any duplicate rows in DataFrame

        if df['Program Name'].duplicated().any():
            print("""<-----Alert------> There are duplicate rows in the DataFrame.""")
            duplicates = df[df['Program Name'].duplicated()]
            print("Duplicate Rows:-", duplicates)
            sys.exit("Exiting: Stopped Converting File, Please Check Duplicate Records and Try Converting again.")
        else:
            print("Hurray!!! No duplicate rows in the DataFrame.")

        print('****** Starting Program Details Subsheet ********')
        try:
            df = df.rename(columns= {'English - IELTS':'English-IELTS', 'English - PTE':'English-PTE'
                                     , "English - TOEFL IBT":"English-TOEFL-IBT", "English-TOEFL-PBT":"English - TOEFL PBT"})
        #
        except:
            pass
        df.drop(['Accommodation Options',
           'Unnamed: 23', 'Unnamed: 24', 'Unnamed: 25', 'Work Permit Option',
           'Unnamed: 27', 'Unnamed: 28', 'Work Experience / Internship', 'Intakes', 'Intakes Start Date',
           'Unnamed: 30', 'Unnamed: 31', 'Unnamed: 32', 'English-IELTS', 'Unnamed: 38', 'Unnamed: 39', 'Unnamed: 40',
           'Unnamed: 41', 'English-PTE', 'Unnamed: 43', 'Unnamed: 44',
           'Unnamed: 45', 'Unnamed: 46', 'Duolingo', 'English-TOEFL-IBT',
           'Unnamed: 49', 'Unnamed: 50', 'Unnamed: 51', 'Unnamed: 52',
           'English - TOEFL PBT', 'Unnamed: 54', 'Unnamed: 55', 'Unnamed: 56',
           'Unnamed: 57', 'English Scores', 'Unnamed: 59', 'Unnamed: 60',
           'Unnamed: 61', 'Unnamed: 62', 'Unnamed: 63', 'Unnamed: 64', 'Subject',
           'Unnamed: 66', 'Unnamed: 67', 'Unnamed: 68', 'Academic Requirement',
           'Unnamed: 70', 'Unnamed: 71', 'Unnamed: 72','Unnamed: 74', 'Mandatory Documents', 'Unnamed: 76' ], axis=1, inplace=True)
        df.drop(index=0)
        df[["Conditional Offer Letter",'On Campus',"Off Campus",'Homestay',"Private",'Post Graduate Work Permit','Program with Co-op','Work while Study', "Work experience required yes/NO","Years of Work Experience", "Co-Op/Internship/Field placement/WIL", "Duration of Co-Op/Internship/Field placement/WIL"]]=''
        df.drop(index=0, inplace=True) #To Drop First Row in DataFramea
        desired_order = ["Sr. No.","Institute Name","Program Name","Program Alias Name", "Program Code", "Program Category", "Discipline", "Specialization", "Mode (Full Time, Online)", "Status (Open, Close)", "Duration of Program", "Duration Category", "No of Semester", "Currency Code", "Level of Education", "Average Processing Time", "Application Fee", "Tuition Fees","Campus", "Conditional Offer Letter", "On Campus", "Off Campus","Homestay", "Private", "Post Graduate Work Permit", "Program with Co-op", "Work while Study", "Work experience required yes/NO","Years of Work Experience", "Co-Op/Internship/Field placement/WIL", "Duration of Co-Op/Internship/Field placement/WIL", "Link of the Program", "Description of the Program","Keywords to search program", "Region","Additional Requirement"]
        df = df[desired_order]
        df['Additional Requirement'] = ""
        df = df.rename(columns={"Region": "Region_AD", "Additional Requirement":"Additional requirement"})
        #df.to_excel("ProgramDet.xlsx")
        print("******** Creating Program Details Dataframe Output ********** ")
        return df
#
#         file_name = os.path.basename(file_path)
#         output_path = os.path.join(output_folder, "ProgramDetails_"+file_name)
#         with pd.ExcelWriter(output_path, engine = 'openpyxl') as writer:
#             df.to_excel(writer, index=False)
    except Exception as e:
        print(e)
        pass

