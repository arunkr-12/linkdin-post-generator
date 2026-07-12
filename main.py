import streamlit as st
from few_shots import FewShotPosts
from post_generator import generate_post
def main():
    st.title("LinkDin Post Generator")
    col1,col2,col3=st.columns(3)
    fs=FewShotPosts()
    length_option=["short","medium","long"]
    language_option=['English','Hinglish']
    with col1:
        selected_tag=st.selectbox("Title",options=fs.get_tags())
    with col2:
        selected_length=st.selectbox("Length",options=length_option)
    with col3:
        selected_language=st.selectbox("Language",options=language_option)
    if st.button("Generate"):
        post=generate_post(tag=selected_tag,length=selected_length,language=selected_language)
        st.write(post)



if __name__=="__main__":
    main()