import streamlit as st



st.write("Hello World")

st.title("Hello Streamlit")
st.write("This is my first Streamlit app")
st.header("Welcome to Streamlit")
st.subheader("This is my subheader")
st.text("This is a plan text")

if st.button("Click me !"):
    st.write("Button Clicked!")

agree=st.checkbox("I agree")
if agree:
   st.write("you agreed!")

level=st.slider("Select the level :",1,10,5)
st.write(f"Selected level:{level}")

uploaded_file=st.file_uploader("upload a File ",type=["csv","txt"])

if uploaded_file is not None:
    df=pd.read_csv(uploaded_file)
    st.write(df.head())

