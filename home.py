import streamlit as st
st.title('welcome to pizza hup' , anchor = False)
st.markdown('### the best pizza')
st.image('D:\code camp\images\hero.jpg')
st.divider()
col1 , col2 = st.columns(2)
with col1 :
    with st.container(border=True):
        st.subheader('Hungry?')
        st.write('start exploring')
        if st.button('Show menu' , use_container_width=True ):
            st.switch_page('pages/menu.py')

with col2 :
    with st.container(border=True):
        st.subheader('Need Help?')
        st.write('chat with Ai')
        if st.button('bot' , use_container_width=True ):
            st.switch_page('pages/chatbot.py')
