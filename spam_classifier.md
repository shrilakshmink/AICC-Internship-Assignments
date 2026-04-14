# Spam Classifier Design

## Objective
To classify messages as Spam or Not Spam.

---

## Features (Input Data)
- Presence of keywords (free, win, offer, money)
- Message length
- Number of links
- Use of capital letters
- Special characters (!, $$$)

---

## Data Needed
- Collection of SMS or emails labeled as spam or not spam
- Balanced dataset for better accuracy

---

## Possible Mistakes

1. False Positive  
   - Normal message marked as spam  
   Example: "Get free notes from teacher"

2. False Negative  
   - Spam message marked as normal  
   Example: "Win cash now!!!"

---

## Challenges
- Slang and informal language
- Evolving spam patterns
- Short messages with little context

---

## Conclusion
A spam classifier uses features and patterns to detect unwanted messages, but careful tuning is required to reduce errors.