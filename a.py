import streamlit as st
import joblib
# Load the trained model
model=joblib.load('Decision_Tree_Regressor.pkl')
st.title("Decision Tree Regressor")
st.write("Enter the details to predict the target variable")
# Define the input fields for the user to enter data
feature1=st.number_input("Hours_Studied")
feature2=st.number_input("Attendence",min_value=0,max_value=100,step=1)
feature3=st.number_input("Sleep_Hours",min_value=0,max_value=100,step=1)
feature4=st.number_input("Previous_Score",min_value=0,max_value=100,step=1)
option=st.selectbox("Internet_Access",("Yes","No"))
if option =="Yes":
    feature5=1
else:
    feature5=0
feature6 = st.number_input("Tutor_Session",min_value = 0, max_value = 10,step = 1)
feature7 = st.number_input("Physical_Activity",min_value = 0, max_value = 10,step = 1)
# Create a button to trigger the prediction
if st.button("Predict"):
    input_data=[[feature1,feature2,feature3,feature4,feature5,feature6,feature7]]
    prediction=model.predict(input_data)
    st.write("Predicted Target Variable:",prediction[0])