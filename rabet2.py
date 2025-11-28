import pandas as pd
import streamlit as st
from new_employee import enter_employ
df=pd.read_excel("F:\\project\\pro_rabet\\Data Set.xlsx",sheet_name="Production Staff")
df=df[['Employee Name','Pay','Manager Name','Abutments/Hour Wk 1']]
#تابعی که نام کارمند را می گیره و با اسامی کارمند ها در ستون هربوطه مقایسه می کنه
# contains  اسامی شامل اسم وارد شده به تابع را فیلتر می کنه
# case=fals همه را حروف کوچک می کنه 
def search_employee(name_employee):
    result_serch=df[df["Employee Name"].str.contains(name_employee,case=False)]
    return(result_serch)

#ساخت رابط کاربری
#1)) کاربر با وارد کردن اسم کارمند اطلاعات  کارمند برای او نمایش داده شود
#وارد کردن اسم کارمند توسط کاربر
enter_name=st.text_input("employee name:")
result_name=search_employee(enter_name)    # صدا زدن تابع با اسم کارمند
result_name.columns=['Employee Name','Pay','Manager Name','Abutments/Hour Wk 1']
# خروجی برای کاربر به صورت جدول
st.dataframe(result_name)

#2)) وارد کردن اطلاعات کارمند جدید 
#وارد کردن اطلاعات جدید توسط کاربر
new_name=st.text_input("new name employee")
new_pay=st.text_input("pay")
new_manager=st.text_input("manager")
new_AbutmentsHou_Wk_1=st.text_input("Abu wk 1")

df_2=enter_employ(new_name,new_pay,new_manager,new_AbutmentsHou_Wk_1)
df_new=pd.concat([df,df_2],ignore_index=True)
df_new.to_excel("f:\\project\\pro_rabet\\Data_new.xlsx")

  
