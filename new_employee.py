
def enter_employ(name,pay,manager,Abutments):
    import pandas as pd
    import streamlit as st
    if "employee" not in st.session_state:  #اگر این شرط را نزاری، در تکرار اجرای اسکریپت مقدار قبلی ذخیره در کلید را خالی می کنه  
      st.session_state["employee"]=[]
    #**با زدن دکمه ثبت اطلاعات به صورت یک دیکشنری در لیستی که مقدار کلید employee است اضافه می شود
    df_new=pd.DataFrame(st.session_state["employee"])
    if st.button("ثبت"):
      st.session_state["employee"].append({"Employee Name":name,"Pay":pay,"Manager Name":manager,"Abutments/Hour Wk 1":Abutments})
      df_new=pd.DataFrame(st.session_state["employee"])
      st.dataframe(df_new)
      
    #**با زدن ثبت نهایی تمام اطلاعات که به صورت دیتا فرم است در یک فایل اکسل ذخیره شود  
    if st.button("ثبت نهایی"):
      st.success(f"اطلاعات کارمندبا موفقیت در فایل اکسل ذخیره شد.")
      return(df_new)    
      
      
