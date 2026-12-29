import pandas as pd
import os

from nltk.corpus.europarl_raw import english

from Intakes import get_intakes
from Document import get_docs
from ProgramDetails import get_programdetails
from EnglishReq import get_Reqs
from fees import get_fee
from Final import get_final
from Additional_Requirements import get_additionalrequirements
import warnings
# Suppress all warnings
warnings.filterwarnings('ignore')

def fetching_dataframe(filepath):
    # Extract the file name without extension
    inst_name = os.path.splitext(os.path.basename(file_path))[0]

    print(f"********* Fetching DataFrame for : {inst_name} *****************")
    programdetails_df = get_programdetails(filepath)
    intakes_df = get_intakes(filepath)
    documents_df = get_docs(filepath)
    reqs_df = get_Reqs(filepath)
    fees_df = get_fee(filepath)
    additionalreq_df = get_additionalrequirements(filepath)
    final_df = get_final(additionalreq_df)
    #final_df = get_final(filepath)
    output_folder = "Output/"+"New_"+file_name

    # #programdetails_df = get_programdetails(filepath)
    # intakes_df = get_intakes(filepath)
    # #documents_df = get_docs(filepath)
    # #reqs_df = get_Reqs(filepath)
    # fees_df = get_fee(filepath)
    # #additionalreq_df = get_additionalrequirements(filepath)
    # #final_df = get_final(filepath)
    # output_folder = "Output/" + "New_" + file_name

    try:
        with pd.ExcelWriter(output_folder) as writer:
            programdetails_df.to_excel(writer, sheet_name="Program Details", index=False)
            intakes_df.to_excel(writer, sheet_name="Intakes", index=False)
            documents_df.to_excel(writer, sheet_name="Documents", index=False)
            fees_df.to_excel(writer, sheet_name="Fees", index=False)
            reqs_df.to_excel(writer, sheet_name="Requirements", index=False,)
            #reqs_df.to_excel(writer, sheet_name="Requirements", index=False, )
            #additionalreq_df.to_excel(writer, sheet_name="Formula", index=False,)
            final_df.to_excel(writer, sheet_name='Addition Req', index=False)

        print(f"Sheets Created for: {inst_name} ")

    except Exception as e:
        print("Excel Writer:-", e)

input_folder = "./Input"
output_folder = "./Output/"

# Check if output folder exists; if not, create it
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# Iterate through each file in the input folder
for file_name in os.listdir(input_folder):
    # Ensure the file is an Excel file
    if file_name.endswith(".xlsx"):
        file_path = os.path.join(input_folder, file_name)
        fetching_dataframe(file_path)


#df = df.rename(columns = {"English-TOEFL-PBT": "English - TOEFL PBT","English-TOEFL IBT":"English-TOEFL-IBT"})
            # df = df.rename(columns={"English-TOEFL-PBT": "English - TOEFL PBT", "English-TOEFL IBT": "English-TOEFL-IBT",
            #                 'English - IELTS': "English-IELTS", "English - PTE": "English-PTE"})