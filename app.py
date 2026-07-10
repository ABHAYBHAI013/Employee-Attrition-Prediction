import streamlit as st 
import joblib
import pandas as pd 
import numpy as np 


model =joblib.load('LogisticRegression.pkl')
scaler =joblib.load('scaler.pkl') 
columns = joblib.load('columns.pkl')  


st.title('👨‍💼Employee Attrition prediction system')
st.subheader('### predict whether an employee is likely to leave the company')  


st.header('🚹Personal Information')
age = st.slider('Age',1,60,20) 
Gender = st.radio('Gender',['Male','Female'])
Education = st.selectbox('Your education lavel',[1,2,3,4,5])
EducationField = st.selectbox('Your Education Field',[   'Life Sciences',            'Other',          'Medical',
        'Marketing', 'Technical Degree',  'Human Resources'])


st.header('💼Job Information')
Department = st.selectbox('Department',['Sales','Research & Development','Human Resources']) 
Jobrole = st.selectbox('Job_Role',['Sales Executive','Research Scientist','Laboratory Technician','Manufacturing Director','Healthcare Representative','Manager','Sales Representative','Research Director','Human Resources'])   
JobInvolvement = st.selectbox('job involvent leval',[1,2,3,4])
JobSatisfaction = st.radio('Job Satisfaction Lavel',[1,2,3,4])
OverTime = st.selectbox('🤔Do you work overtime ? ',['Yes','No'])


st.header('💰Salary information')
MonthlyIncome = st.number_input('monthly income',min_value = 1000,max_value =25000,value = 5000) 
HourlyRate = st.slider('Hourlyrate',30,100,40)
DailyRate = st.number_input('DAilyRate',min_value =1,max_value = 1600,value =500 )
PercentSalaryHike = st.slider('last salary hike (%)',10,25,15)
income_per_year = MonthlyIncome * 12



st.header('📈Experiance information') 
TotalWorkingYears = st.slider('Total working year',0,40,5)
NumCompaniesWorked = st.slider('Previous companies worked',0,9,2) 
DistanceFromHome = st.slider('Distance from home(km)',1,30,5) 
PerformanceRating = st.selectbox('performance rating ',[3,4],help ='3 = good performance, 4 = excellent performance')



if st.button('prediction'): 
    if income_per_year <= 60000:
        salary_group = 'low'
    elif income_per_year <= 120000:
        salary_group = 'medium'
    elif income_per_year <= 180000: 
        salary_group = 'high'
    else: 
        salary_group = 'very_high'
    raw_input = {
        'Age':age,
        'Gender_'+ Gender: 1,
        'Education': Education,
        'EducationField_'+EducationField:1,
        'Department_'+Department:1,
        'JobRole_'+Jobrole:1,
        'JobInvolvement':JobInvolvement,
        'JobSatisfaction':JobSatisfaction,
        'OverTime_'+OverTime:1,
        'MonthlyIncome':MonthlyIncome,
        'HourlyRate':HourlyRate,
        'DailyRate':DailyRate,
        'PercentSalaryHike':PercentSalaryHike,
        'income_per_year':income_per_year,
        'PerformanceRating':PerformanceRating,
        'TotalWorkingYears':TotalWorkingYears,
        'NumCompaniesWorked':NumCompaniesWorked,
        'DistanceFromHome':DistanceFromHome,
        'income_group_'+salary_group:1
}
    input_df = pd.DataFrame([raw_input])
    for col in columns:
        if col not in input_df.columns:
            input_df[col] = 0

    input_df =input_df[columns]
    scaled_input = scaler.transform(input_df)

    prediction = model.predict(scaled_input)[0]
    probability = model.predict_proba(scaled_input)[0][1]
    st.write(f"Attrition Probability: {probability:.2%}")

    if probability < 0.30 :
        st.success('🟢low Attrition Risk')
    elif probability < 0.60:
        st.warning('🟡medium Attrition Risk')
    else:
        st.error('🧧 high risk attririon')  
    
st.caption("Developed by Abhay Solanki")













