import pandas as pd
import numpy as np
def get_Reqs(file_path):
    columns = ['Institute Name', 'Program Name',
           'English-IELTS', 'Unnamed: 38', 'Unnamed: 39', 'Unnamed: 40',
           'Unnamed: 41', 'English-PTE', 'Unnamed: 43', 'Unnamed: 44',
           'Unnamed: 45', 'Unnamed: 46', 'Duolingo', 'English-TOEFL-IBT',
           'Unnamed: 49', 'Unnamed: 50', 'Unnamed: 51', 'Unnamed: 52',
           'English - TOEFL PBT', 'Unnamed: 54', 'Unnamed: 55', 'Unnamed: 56',
           'Unnamed: 57']
    try:
#English - TOEFL PBT
        #df = pd.read_excel('Input/ProgramSheet_Arkansas State University.xlsx', header=None, names=columns)
        df = pd.read_excel(file_path, header=None, names=columns)
        df = df.rename(columns=lambda x: x.strip()) #Removal of Whitespaces
        try: #Renaming Toefl PBT

            df = df.rename(columns={'English - IELTS': 'English-IELTS', 'English - PTE': 'English-PTE',
                   "English - TOEFL IBT": "English-TOEFL-IBT", "English - TOEFL-PBT": "English - TOEFL PBT"})
        except:
            pass

        #print(df.columns)
        # df.reset_index(drop=True, inplace=True)
        print('****** Starting English Requirements Subsheet ********')

        table = []
        i = 0
        count = 1
        for row, index in df.iterrows():

            if count < 3:
                count += 1
            else:

                columns_for_update = dict()

                if pd.notna(row[37]):
                    i += 1
                    columns_for_update['S. No.'] = i
                    columns_for_update['Institute Name'] = row[1]
                    columns_for_update['Program Name'] = row[2]
                    columns_for_update['Requirement (English Exam/ Subjects/ Academics)'] = 'IELTS'
                    columns_for_update['Overall Score'] = row[37]
                    columns_for_update['RequirementType (English / Subject / Academic / Additional)'] = 1
                    columns_for_update['RegionId'] = 'All'
                    columns_for_update['ScoreL'] = row[38]
                    columns_for_update['ScoreR'] = row[39]
                    columns_for_update['ScoreW'] = row[40]
                    columns_for_update['ScoreS'] = row[41]
                    columns_for_update['Grade'] = ''
                    columns_for_update['AdditionalReq'] = ''
                    columns_for_update['GradeScheme'] = ''
                    columns_for_update['Board'] = ''
                    columns_for_update['Province'] = ''
                    columns_for_update['Noofsubject'] = ''
                    table.append(columns_for_update)

                columns_for_update = dict()
                if pd.notna(row[42]):
                    i += 1
                    columns_for_update['S. No.'] = i
                    columns_for_update['Institute Name'] = row[1]
                    columns_for_update['Program Name'] = row[2]
                    columns_for_update['Requirement (English Exam/ Subjects/ Academics)'] = 'PTE'
                    columns_for_update['Overall Score'] = row[42]
                    columns_for_update['RequirementType (English / Subject / Academic / Additional)'] = 1
                    columns_for_update['RegionId'] = 'All'
                    columns_for_update['ScoreL'] = row[43]
                    columns_for_update['ScoreR'] = row[44]
                    columns_for_update['ScoreW'] = row[45]
                    columns_for_update['ScoreS'] = row[46]
                    columns_for_update['Grade'] = ''
                    columns_for_update['AdditionalReq'] = ''
                    columns_for_update['GradeScheme'] = ''
                    columns_for_update['Board'] = ''
                    columns_for_update['Province'] = ''
                    columns_for_update['Noofsubject'] = ''
                    table.append(columns_for_update)

                columns_for_update = dict()
                if pd.notna(row[47]):
                    i += 1
                    columns_for_update['S. No.'] = i
                    columns_for_update['Institute Name'] = row[1]
                    columns_for_update['Program Name'] = row[2]
                    columns_for_update['Requirement (English Exam/ Subjects/ Academics)'] = 'Duolingo'
                    columns_for_update['Overall Score'] = row[47]
                    columns_for_update['RequirementType (English / Subject / Academic / Additional)'] = 1
                    columns_for_update['RegionId'] = 'All'
                    columns_for_update['ScoreL'] = ''
                    columns_for_update['ScoreR'] = ''
                    columns_for_update['ScoreW'] = ''
                    columns_for_update['ScoreS'] = ''
                    columns_for_update['Grade'] = ''
                    columns_for_update['AdditionalReq'] = ''
                    columns_for_update['GradeScheme'] = ''
                    columns_for_update['Board'] = ''
                    columns_for_update['Province'] = ''
                    columns_for_update['Noofsubject'] = ''
                    table.append(columns_for_update)

                columns_for_update = dict()
                if pd.notna(row[48]):
                    i += 1
                    columns_for_update['S. No.'] = i
                    columns_for_update['Institute Name'] = row[1]
                    columns_for_update['Program Name'] = row[2]
                    columns_for_update['Requirement (English Exam/ Subjects/ Academics)'] = 'TOEFL iBT'
                    columns_for_update['Overall Score'] = row[48]
                    columns_for_update['RequirementType (English / Subject / Academic / Additional)'] = 1
                    columns_for_update['RegionId'] = 'All'
                    columns_for_update['ScoreL'] = row[49]
                    columns_for_update['ScoreR'] = row[50]
                    columns_for_update['ScoreW'] = row[51]
                    columns_for_update['ScoreS'] = row[52]
                    columns_for_update['Grade'] = ''
                    columns_for_update['AdditionalReq'] = ''
                    columns_for_update['GradeScheme'] = ''
                    columns_for_update['Board'] = ''
                    columns_for_update['Province'] = ''
                    columns_for_update['Noofsubject'] = ''
                    table.append(columns_for_update)

                # columns_for_update = dict()
                # if np.isfinite(row[53]):
                #     i += 1
                #     columns_for_update['S. No.'] = i
                #     columns_for_update['Institute Name'] = row[1]
                #     columns_for_update['Program Name'] = row[2]
                #     columns_for_update['Requirement (English Exam/ Subjects/ Academics)'] = 'TOEFL-PBT'
                #     columns_for_update['Overall Score'] = row[53]
                #     columns_for_update['RequirementType (English / Subject / Academic / Additional)'] = 1
                #     columns_for_update['RegionId'] = 'All'
                #     columns_for_update['ScoreL'] = row[54]
                #     columns_for_update['ScoreR'] = row[55]
                #     columns_for_update['ScoreW'] = row[56]
                #     columns_for_update['ScoreS'] = row[57]
                #     columns_for_update['Grade'] = ''
                #     columns_for_update['AdditionalReq'] = ''
                #     columns_for_update['GradeScheme'] = ''
                #     columns_for_update['Board'] = ''
                #     columns_for_update['Province'] = ''
                #     columns_for_update['Noofsubject'] = ''
                #     table.append(columns_for_update)

        df1 = pd.DataFrame(table)
        # df1.reset_index(drop=True,inplace=True)
        #df1.to_excel('Output/test.xlsx', index=False)
        print("*********** Creating English Requirements Dataframe Output *************")
        return df1
    except Exception as e:
        print("In Exception English", e)
