import streamlit as st
import nltk
from nltk.corpus import words

st.title("Wordle reCLUEr")
# Alternative: Use a local image


st.image("https://www.nytimes.com/games-assets/v2/wordle/wordle-icon.svg")

@st.cache_data
def download():
    nltk.download('words')
download()

five_letters = [word for word in words.words() if len(word) == 5 ]

# create a five column grid of letters
[a,b,c,d,e] = st.columns(5)

with a: 
    first_letter = st.text_input(label="1st", value='a')
with b: 
    second_letter = st.text_input(label="2nd", value='b')
with c: 
    third_letter = st.text_input(label="3rd", value='c')
with d: 
    fourth_letter = st.text_input(label="4th", value='')
with e: 
    fifth_letter = st.text_input(label="5th", value='t')

#combine all the letters
clue = first_letter+second_letter+third_letter+fourth_letter+fifth_letter

st.markdown("### clue")

st.write(clue)

st.markdown("### Exclusion Letters")

exclusions = st.text_input(label="exclusions")

st.markdown("# Wordle Clues")

#this is empty list to show all the clue words
clue_result = []

for word in five_letters:
    if all(c in word for c in clue) and not any(c in word for c in exclusions):
        clue_result.append(word)
        
    
st .write(clue_result)