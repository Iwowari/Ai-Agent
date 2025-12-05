import streamlit as st

def main():
    st.title("My Simple Streamlit App")
    
    st.write("Welcome! This is a simple app to demonstrate Streamlit.")
    
    name = st.text_input("What's your name?", "World")
    
    if st.button("Say Hello"):
        st.success(f"Hello, {name}!")
        
    st.sidebar.header("About")
    st.sidebar.text("Created with Streamlit")

if __name__ == "__main__":
    main()
