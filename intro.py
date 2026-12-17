import streamlit as st

st.title("Talk to Agent")
st.write("This app demostrates a conversational agent that can answer questions and provide information based on user input. You can ask questions, and the agent will respond accordingly.")

# Take Obtained Marks
obtMarks = st.number_input("Enter Obtained Marks:", min_value=0, max_value=100, step=1)
totalMarks = st.number_input("Enter Total Marks:", min_value=1, max_value=100, step=1)


# calculate Percentage
if st.button("Calculate Percentage"):
    percentage = (obtMarks / totalMarks) * 100
    st.write(f"Percentage: {percentage:.2f}%")
else:
    st.write("Please enter the obtained marks and total marks, then click 'Calculate Percentage' to see the result.")
