import streamlit as st
import logging

# Log errors to a file
logging.basicConfig(
    filename="dashlytics.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def handle_error(exception, message="Something went wrong. Please try again later."):
    logging.exception(exception)
    st.error(message)