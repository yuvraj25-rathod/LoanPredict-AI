import streamlit as st
import joblib
import base64
from pathlib import Path
import time

model=joblib.load("LoanAI.pkl")

st.set_page_config(page_title="LoanPredict AI",page_icon="🏦",layout="wide")
if "page" not in st.session_state:
    st.session_state.page = "Home"
st.sidebar.image("ICICI Bank Logo on Transparent Background.png")
page=st.sidebar.selectbox("Choose Service",["Home","Apply","About"],index=["Home", "Apply", "About"].index(st.session_state.page))
image_path = Path("OIP.webp")

with open(image_path, "rb") as image_file:
    encoded_image = base64.b64encode(
        image_file.read()
    ).decode()

st.markdown(f"""
<style>

.stApp {{
    background-image:
        linear-gradient(
            rgba(255,255,255,0.88),
            rgba(255,255,255,0.88)
        ),
        url("data:image/jpeg;base64,{encoded_image}");

    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
    background-attachment: fixed;
}}

</style>
""", unsafe_allow_html=True)
              

if page=="Home":
    st.title('Welcome to ICICI Bank !')
    st.image("WhatsApp Image 2026-12-23 at 6.29.03 PM.jpeg")
    if st.button("Apply For Loan"):
       st.session_state.page = "Apply"
       st.rerun()

if page=="Apply":
    try:   
        st.title("Welcome to Apply Loan ICICI Bank !")
    
            
        data={
    "Business":0,
    "Employee":1,
    "Self_Employee":2
}

        education={
    "Yes":0,
    "No":1
}

        loan={
 "Business":0,
 "Home":3,
 "Car":1,
 "Personal":4,
 "Education":2  
}


        col1,col2,col3=st.columns(3)

        with col1:
            loan_types=st.selectbox("Select the Loan Type",["Business","Home","Car","Personal","Education"])
        with col2:
            Education=st.selectbox("Are you Graduate?",["Yes","No"])
        with col3:
            working=st.selectbox("Profission:",["Business","Employee","Self_Employee"])

        col1,col2,col3=st.columns(3)    
        with col1:
            income_annum=st.text_input("Enter Your Annual income")
        with col2:
            loan_amount=st.text_input("Enter Your Requested loan amount")
        with col3:
            loan_term=st.text_input("Enter Your Loan repayment period ")

        col1,col2,col3=st.columns(3)
        with col1:
            cibil_score=st.text_input("Enter Your Credit score")
        with col2:
            residential_assets_value=st.text_input("Enter Your 	Residential property value ")
        with col3:
            bank_asset_value=st.text_input("Enter Your 	Bank assets")

        if st.button("Submit"):
            res=model.predict([[loan.get(loan_types),education.get(Education),data.get(working),income_annum,loan_amount,loan_term,
                       cibil_score, residential_assets_value,bank_asset_value]])
            income_annum=int(income_annum)
            loan_amount=int(loan_amount)
            cibil_score=int(cibil_score)
            loan_term= int(loan_term)
            residential_assets_value=int(residential_assets_value)
            bank_asset_value=int(bank_asset_value)
            st.header("Checking Your Cibil Score !")
            time.sleep(3)
            if res[0]==0:
                st.success("Approved...........!")
                st.subheader("🎉 Congratulations..!")
            else:
                st.error("Rejected.............!")
                st.subheader("🙏 Please Try Again After a Few Days.........!")
        if st.button("About"):
               st.session_state.page = "About"
               st.rerun()
    except ValueError:
        st.header("Please enter only an integer.")
        st.header("Please Fill the all blocks")
    
if page=="About":
    st.title("🏦 About ICICI Bank – LoanPredict AI!")
    st.markdown("""
    ### 🤖 Project Introduction

    LoanPredict AI is a Machine Learning-based loan approval
    prediction application developed using Python and Streamlit.

    It predicts whether a loan application is likely to be
    Approved or Rejected based on the information entered by
    the customer.

    ### 🎯 Project Objectives

    - Predict loan approval using Machine Learning.
    - Analyze customer financial information.
    - Consider credit score and asset details.
    - Provide a simple and interactive user interface.
    - Display an instant prediction result.

    ### ⚙️ Technologies Used

    - Python
    - Streamlit
    - Scikit-learn
    - Pandas
    - Joblib
### 🧠 Machine Learning Algorithm

    **Algorithm: Random Forest Classifier**

    Random Forest is a Supervised Machine Learning algorithm
    used for classification. It combines the predictions of
    multiple Decision Trees to produce a final prediction.

    In this project, it is used to classify loan applications
    into two possible outcomes: Approved or Rejected.

    ### 🛠️ Model Development Tools

    - Algorithm: RandomForestClassifier
    - Machine Learning Library: Scikit-learn
    - Learning Type: Supervised Learning
    - Problem Type: Binary Classification
    - Data Splitting: train_test_split
    - Encoding: LabelEncoder
    - Model Saving and Loading: Joblib

    ### 📊 Input Features

    The application collects these customer details:

    1. Loan Type
    2. Education
    3. Employment Status
    4. Annual Income
    5. Requested Loan Amount
    6. Loan Repayment Period
    7. CIBIL Score
    8. Residential Assets Value
    9. Bank Assets Value

    ### 🔄 Working Process

    1. Customer enters the required information.
    2. Categorical inputs are converted into numerical values.
    3. The trained Random Forest model processes the inputs.
    4. The model predicts the loan application outcome.
    5. The application displays Approved or Rejected.

    ### 📦 Model Deployment

    - Trained Model File: LoanAI.pkl
    - Model Loading: joblib.load()
    - Prediction Function: model.predict()


    ### 👨‍💻 Developed By

    **Yuvraj Rathod**

    Python | Machine Learning | Data Analytics | Streamlit

    ---
    """)
    if st.button("Home"):
        st.session_state.page = "Home"
        st.rerun()