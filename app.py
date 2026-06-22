import streamlit as st

st.sidebar.image("assets/profile.jpg",width=120)
st.sidebar.title("Anmol Sharma")
st.sidebar.caption("AI/ML Student")
page = st.sidebar.radio("Content:", ["Home","About","Skills","Projects","Contact"])

if page == "Home":
    st.title('Anmol Sharma')
    st.subheader('AI/ML Student & Aspiring ML Engineer')
    st.write('Building AI applications with Python, Machine Learning, and Generative AI.')
    st.divider()
elif page == "About":
    st.header('About me')
    st.subheader('Education')
    st.write("Bachelor's Student in Artificial Intelligence & Machine Learning")
    st.write("Chaman Lal College")

    st.subheader('Interest')
    st.write('Playing video games')

    st.subheader('Career goals')
    st.write('Aspiring Machine Learning Engineer focused on building real-world AI systems and scalable applications.')

elif page == "Skills":
    st.header('Skills')
    st.subheader('Programming')
    st.markdown("""
    - Python
    - SQL
    """)
    st.subheader('Machine Learning')
    st.markdown("""
    - Scikit-learn
    - Pandas
    """)
    st.subheader('Tools')
    st.markdown("""
    - Git
    - Github
    - Streamlit
    """)

elif page == "Projects":
    st.header('Projects')
    st.subheader("PDF Chatbot")
    st.write("RAG application that allows users to chat with uploaded PDFs.")

    st.subheader("AI Data Analyst")
    st.write("An AI that analyze input data and give insights")

    st.subheader("Sales Dashboard")
    st.write("A Dashboard which displays the sales in graphs, charts etc")

elif page == "Contact":
    st.header('Contact Section')
    st.markdown("""
- 📧 <a href="mailto:anmolshiv1974@gmail.com">Email</a>
- 💻 <a href="https://github.com/Anmol-Sudo">GitHub</a>
- 🔗 <a href="https://linkedin.com/in/YOUR_LINKEDIN">LinkedIn</a>
""", unsafe_allow_html=True)