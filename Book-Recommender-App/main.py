import streamlit as st
import pandas as pd
from recommender import get_popular_books, recommend

# Load dataset
books = pd.read_csv("Data/books.csv")

# Page config
st.set_page_config(
    page_title="Book Recommendation System",
    layout="wide"
)

st.title("📚 Book Recommendation System")

# Sidebar
st.sidebar.title("🔍 Navigation")
option = st.sidebar.radio("Choose an option", ["Home", "Recommend", "Search"])

# ---------------- HOME (Popular Books) ----------------
if option == "Home":
    st.subheader("🔥 Popular Books")

    popular_books = get_popular_books()

    cols = st.columns(5)
    for i, row in popular_books.iterrows():
        with cols[i % 5]:
            st.image(row["Image-URL-M"], use_container_width=True)
            st.markdown(f"**{row['Book-Title']}**")
            st.caption(row["Book-Author"])

# ---------------- RECOMMEND ----------------
elif option == "Recommend":
    st.subheader("✨ Recommend Books")

    book_name = st.text_input("Enter Book Name")

    if st.button("Recommend"):
        if book_name.strip() == "":
            st.warning("Please enter a book name")
        else:
            recommendations = recommend(book_name)

            if not recommendations:
                st.error("No recommendations found")
            else:
                st.success("Recommended Books")

                cols = st.columns(4)
                for i, book in enumerate(recommendations):
                    with cols[i % 4]:
                        st.image(book[2], use_container_width=True)
                        st.markdown(f"**{book[0]}**")
                        st.caption(book[1])

# ---------------- SEARCH ----------------
elif option == "Search":
    st.subheader("🔎 Search Books")

    query = st.text_input("Search by book title")

    if query:
        query = query.lower()

        matched_books = books[
            books["Book-Title"]
            .str.lower()
            .str.contains(query, na=False, regex=False)
        ]

        if matched_books.empty:
            st.warning("No books found")
        else:
            st.success(f"Found {len(matched_books)} books")

            cols = st.columns(5)
            for i, row in matched_books.iterrows():
                with cols[i % 5]:
                    st.image(row["Image-URL-M"], use_container_width=True)
                    st.markdown(f"**{row['Book-Title']}**")
                    st.caption(row["Book-Author"])
