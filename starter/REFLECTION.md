**Written Reflection**

### Assumptions (Question, Assumption, Risk)

**1. Assumption 1**  
- **Question:** What have you considered as a low stock for a current type of book?  
- **Assumption:** 5 items left for a title will be considered low enough to notify the seller.  
- **Risk:** The store owner may notify me of their preferred threshold, or I may need to calculate average sales amounts to arrive at a more data-driven number.

**2. Assumption 2**  
- **Question:** What categories sell the most so we can post them at the top?  
- **Assumption:** Classic books sell decently well, so I will recommend placing that category first.  
- **Risk:** Pinning the wrong categories at the top creates scrolling friction for staff during customer lookups and may hide high-turnover genres that run out the fastest.

---

### The 3+ Edge Cases You Found and Handled

1. Line 177: `ADD,Little Women,five,Classic`  
2. Line 254: `REMOVE,Alice's Adventures in Wonderland,9999`  
3. Line 58: empty row  

For these edge cases, my code either ignores the problematic lines or handles the error during validation so that it does not break the print output.

---

### Function Scope

The reason a variable inside a function does not change a variable elsewhere is because it exists only within the function’s local scope (and, in this case, inside a loop). Variables defined inside a loop or function are only accessible while that block of code is running. If the same name were accessible from outside, the program could crash or produce incorrect results because the two variables would hold different values.

---

### Search Complexity: Linear Scan vs. Dict Lookup

A list is holding my items. What `find_item` does is search through that list. If the item is at the very bottom, it still searches the entire list and checks each line to see if it can locate the requested item. It is simply performing a linear scan: it goes through the items, converts the title to lowercase, and returns the item if it matches. If no match is found, it returns `None`.

If I use this on a 25-item list and then switch to a 10,000-item list, the function still has to examine all 10,000 items. On average, it will therefore perform roughly 400 times more work. The time complexity of `find_item` is **O(n)**.

---

### AI-Assisted Edge-Case Discovery

If I had to ask an AI to identify three edge cases, I would say:  
“Scan through this .txt file, identify the top 3 abnormal lines, and explain how they might affect my code later when creating a processed list.”

To actually verify the errors, I would either run the code in my Python file or create a small sandbox, introduce those problematic lines, and inspect the results myself.

---

### One Real AI Prompt, Checked

**Prompt used:**  
Scan through this .txt file, identify the top 3 abnormal lines, and explain how they might affect my code later when creating a processed list.

- **Technique:** The AI used relevant context and supporting evidence both to substantiate its identification of the error and to enable me to locate the issue independently within the file.

- **What came back:**  
  Impossible Removals & Nonexistent Books (`REMOVE,Alice's Adventures in Wonderland,9999` and `REMOVE,Nonexistent Item Nobody Ever Added,3`)  
  - What’s abnormal: One line tries to remove 9999 copies (far more than exist in stock), and other lines attempt to remove books that were never added.  
  - How it affects the processed list: Removing 9999 without a stock check would turn the inventory count for *Alice’s Adventures in Wonderland* negative (for example, –9975 books) in the final items list.

- **How I checked it:** I used a print statement with a variable to surface whether inconsistencies appeared from these numbers.

- **What the check showed:** The AI’s observation was correct, so I updated my method to ignore quantity values over 100 in order to keep the problem more manageable.
