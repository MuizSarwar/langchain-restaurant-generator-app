import streamlit as st
import langchain_helper




st.title("Resturant Name Generator")
cuisine = st.sidebar.selectbox(
    "Pick a country name...",
    (
        "Australia",
        "Bangladesh",
        "Brazil",
        "Canada",
        "China",
        "Egypt",
        "France",
        "Germany",
        "India",
        "Japan",
        "Mexico",
        "Nigeria",
        "Saudi Arabia",
        "South Africa",
        "United Kingdom",
        "United States"
    )
)




if cuisine:
    response = langchain_helper.generate_restaurant_name_and_items(cuisine)
    st.header(response['restaurant_name'])
    menu_items = response['menu_items'].split(',')
    st.write("***Menu Items are:***")
    for item in menu_items:
        st.write("-",item)





