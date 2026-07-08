import streamlit as st
from PIL import Image

st.title("👗 AI Dressing Room Prototype")

# 1. Initialize Session State
if 'tops' not in st.session_state:
    st.session_state.tops = []
if 'bottoms' not in st.session_state:
    st.session_state.bottoms = []

# 2. Upload Section
st.sidebar.header("Add Clothes")
category = st.sidebar.selectbox("Category", ["Tops", "Bottoms"])
uploaded_file = st.sidebar.file_uploader("Upload image", type=["jpg", "png", "jpeg"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    if st.sidebar.button("Add to Closet"):
        if category == "Tops":
            st.session_state.tops.append(image)
        else:
            st.session_state.bottoms.append(image)
        st.sidebar.success("Added to wardrobe!")

# 3. Gallery Display
st.subheader("Your Wardrobe")

t1, t2 = st.columns(2)
with t1:
    st.write("### Tops")
    for img in st.session_state.tops:
        st.image(img, width=150)

with t2:
    st.write("### Bottoms")
    for img in st.session_state.bottoms:
        st.image(img, width=150)

# 4. Mix & Match
st.divider()
st.subheader("Mix & Match")

col1, col2 = st.columns(2)

with col1:
    if st.session_state.tops:
        top_idx = st.selectbox("Select Top", range(len(st.session_state.tops)), format_func=lambda x: f"Top {x+1}")
        st.image(st.session_state.tops[top_idx], use_container_width=True)
    else:
        st.info("Upload a top first!")

with col2:
    if st.session_state.bottoms:
        bot_idx = st.selectbox("Select Bottom", range(len(st.session_state.bottoms)), format_func=lambda x: f"Bottom {x+1}")
        st.image(st.session_state.bottoms[bot_idx], use_container_width=True)
    else:
        st.info("Upload a bottom first!")