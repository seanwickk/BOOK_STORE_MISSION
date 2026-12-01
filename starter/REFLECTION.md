# Written Reflection


## Assumptions (Question, Assumption, Risk)

1. Assumption 1
   - **Question:** What have you considered as a low stock for a current type of book?
   - **Assumption:** 5 items left for the tittle will be what we assumed to be low enough to notify Seller
   - **Risk:** Store owner notify me their desired amount, or i calculate average amounts to get a mathematical answer  
2. Assumption 2
   - **Question:** what categories sell the most so we post them at the top? 
   - **Assumption:** Classic books sell decently well so ill recommended that first first place.
   - **Risk:** Pinning the wrong categories at the top adds scrolling friction for staff during customer lookups and hides high-turnover genres that run out fastest.

## The 3+ edge cases you found and handled

1. line 177, ADD,Little Women,five,Classic
2. line 254 REMOVE,Alice's Adventures in Wonderland,9999
3. line 58 empty row
 - For both for edge cases my code shall ignore or implement what is causing the error in my print when called to validate.

## Function scope



	The reason my variable inside a function doesn't change a variable elsewhere is because it is inside a loop, and variables inside a loop are only used when that loop runs. If it could be accessed elsewhere, the program would crash because both variables hold different values.

## Search complexity: linear scan vs. dict lookup

A list is holding my items. What find_item does is search. If the item is all the way at the bottom, it still searches all the way through my list and validates each line to see if it can locate the one being asked for. It is simply doing a linear scan. It goes through the items, finds the book, makes the title lowercase, and if it matches, it returns the item. If it doesn’t match, it returns None. If I use this on a 25-item list and then switch to a 10,000-item list, it still has to look through all 10,000 items. So on average it will be doing 400 times the work.

## AI-assisted edge-case discovery

If I had to ask an AI to identify 3 edge cases, I would say: 'Scan through this .txt file, identify the top 3 abnormal lines, and explain how they might affect my code later when creating a processed list. To actually check my the error i would run either in my py file or i could simply create a actually sandbox and run a code with those errors and scan results myself.

## One real AI prompt, checked

 Scan through this .txt file, identify the top 3 abnormal lines, and explain how they might affect my code later when creating a processed list
>
> - **Technique:** The AI used relevant context and supporting evidence both to substantiate its identification of the error and to enable me to locate the issue independently within the file.
> - **What came back:
Impossible Removals & Nonexistent Books (REMOVE,Alice's Adventures in Wonderland,9999 and REMOVE,Nonexistent Item Nobody Ever Added,3)

• What's abnormal: One line tries to remove 9999 copies (far more than exist in stock), and two lines (Nonexistent Item Nobody Ever Added and Another Fake Item) try to remove books that were never added.
• How it affects your processed list:
	• Removing 9999 without a stock check would turn Alice's Adventures in Wonderland into a negative inventory count (e.g., -9975 books) in your final items list.
> - **How I checked it:** I used my method on a varible in a print function to showcase weather Inconsistencies arrive from these numbers.  
> - **What the check showed:** It was correct, so I had my method ignore values over 100 to make this problem more manageable.
>
