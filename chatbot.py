from langchain_google_genai import ChatGoogleGenerativeAI
import streamlit as st
from dotenv import load_dotenv
load_dotenv()
import os
llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash-latest",google_api_key=os.environ.get("GEMINI_API_KEY"))

def write_blog(blog,query,no_words):
    template="write a blog for {blog} job profile for the topic {query} in {no_words} words"
    prompt=template.format(blog=blog,query=query,no_words=no_words)
    resp=llm.invoke(prompt)
    return resp.content

st.header("BLOG Generator")
query=st.text_input("enter the blog topic")
col1,col2=st.columns([1,1])
with col1:
    blog=st.selectbox("writing the blog for ",("reseachers","common people"),index=0)

with col2:
    no_words=st.text_input("number of words")

submit=st.button("Generate Blog")
if submit:
    st.write(write_blog(blog,query,no_words))
