import streamlit as st

# Title
st.set_page_config(page_title="Student Support Chatbot", page_icon="🎓")
st.title("🎓 Student Support Chatbot")

# Description
st.write("Ask any student-related queries like exams, attendance, fees, etc.")

# User input
user_input = st.text_input("Ask your question:")

# Chatbot logic
def chatbot_response(query):
    query = query.lower()

    if "exam" in query:
        return "📅 Exams will start from 10th December."
    
    elif "attendance" in query:
        return "📊 Minimum 75% attendance is required."
    
    elif "library" in query:
        return "📚 Library is open from 9 AM to 5 PM."
    
    elif "fees" in query:
        return "💳 You can pay fees online through the student portal."
    
    elif "holiday" in query:
        return "🎉 Upcoming holiday is on 15th August."
    
    elif "course" in query:
        return "📖 We offer courses in B.Tech, BCA, MCA, and MBA."
    
    else:
        return "❌ Sorry, I don't understand. Please ask something else."

# Display response
if user_input:
    response = chatbot_response(user_input)
    st.success("🤖 " + response)

# Footer
st.markdown("---")
st.caption("Developed as a Student Support AI Chatbot Project")