import streamlit as st
import random


a=random.choice(['rock',"paper",'scissors'])
user=st.text_input("enter a word")


if st.button("check my luck"):
     if a==user:
         st.write("you are luckey you guesssed correctly!!")
         st.balloons()
     else:
         print("don't worry try again!!")
         st.snow()