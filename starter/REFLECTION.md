# Written Reflection

> **Instructions (delete before your final push):** this file has six
> required sections. Fill each one in based on what you actually built,
> not a generic textbook answer. Every block like this one, starting with
> **Instructions (delete before your final push)**, is guidance from us.
> **Delete each one, and every `_TODO_`, once you've written your
> answer.** Keep the `##` headings and your own writing.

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

> **Instructions (delete before your final push):** for each one, give
> the exact line from your data file, what was wrong with it, and what
> your code does about it. Say whether it skips the line or fixes it. See
> `data/SOURCE.md` for the full list of edge-case types. You need at
> least 3 different types.

1. line 177, ADD,Little Women,five,Classic
2. line 254 REMOVE,Alice's Adventures in Wonderland,9999
3. line 58 empty row
 - For both for edge cases my code shall ignore or implement what is causing the error in my print when called to validate.

## Function scope

> **Instructions (delete before your final push):** in your own words,
> why doesn't a variable created inside one of your functions change a
> variable with the same name somewhere else in the script? What would
> break if every variable were visible everywhere?

1.  The reason my variable inside a function doesn't change a variable elsewhere is because it is inside a loop, and variables inside a loop are only used when that loop runs. If it could be accessed elsewhere, the program would crash because both variables hold different values.

## Search complexity: linear scan vs. dict lookup

> **Instructions (delete before your final push):** which data structure
> holds your items (a list, a dict keyed by name, or something else)? How
> does `find_item` look an item up by name? Label your `find_item`'s time
> complexity: O(n) for a linear scan, or O(1) on average for a dict
> lookup. Then explain, using your own code, what happens to
> `find_item`'s runtime if the inventory grows from about 25 items to
> 10,000.

A list is holding my items. What find_item does is search. If the item is all the way at the bottom, it still searches all the way through my list and validates each line to see if it can locate the one being asked for. It is simply doing a linear scan. It goes through the items, finds the book, makes the title lowercase, and if it matches, it returns the item. If it doesn’t match, it returns None. If I use this on a 25-item list and then switch to a 10,000-item list, it still has to look through all 10,000 items. So on average it will be doing 400 times the work.

## AI-assisted edge-case discovery

> **Instructions (delete before your final push):** your data file has
> more edge cases than the 3 you need, and real business data has
> problems nobody planted on purpose. In 1-2 sentences each: what prompt
> would you give an AI assistant to help you think of more kinds of bad
> or unexpected input than you found by hand? How would you check its
> suggestions before trusting them? Name a specific check, not "I'd be
> careful."

If I had to ask an AI to identify 3 edge cases, I would say: 'Scan through this .txt file, identify the top 3 abnormal lines, and explain how they might affect my code later when creating a processed list. To actually check my the error i would run either in my py file or i could simply create a actually sandbox and run a code with those errors and scan results myself.
## One real AI prompt, checked

> **Instructions (delete before your final push):** paste one prompt you
> actually used with an AI during this sprint, word for word, in the box
> below. Then fill in the four lines under it: Scan through this .txt file, identify the top 3 abnormal lines, and explain how they might affect my code later when creating a processed list
>
> - **Technique: The AI used relevant context and supporting evidence both to substantiate its identification of the error and to enable me to locate the issue independently within the file.
> - **What came back:
Impossible Removals & Nonexistent Books (REMOVE,Alice's Adventures in Wonderland,9999 and REMOVE,Nonexistent Item Nobody Ever Added,3)

• What's abnormal: One line tries to remove 9999 copies (far more than exist in stock), and two lines (Nonexistent Item Nobody Ever Added and Another Fake Item) try to remove books that were never added.
• How it affects your processed list:
	• Removing 9999 without a stock check would turn Alice's Adventures in Wonderland into a negative inventory count (e.g., -9975 books) in your final items list.
> - **How I checked it:** one concrete check you ran yourself: a case you
>   worked by hand, a test you wrote, or re-running your code on your
>   data file.
> - **What the check showed:** was the answer right, partly right, or
>   wrong? What did you keep, change or throw out?
>
> Didn't use AI? Write the prompt you would have used, label it "not
> sent", and run the same check on your own code instead.

```text
(paste your prompt here)
```

- **Technique:** _TODO_
- **What came back:** _TODO_
- **How I checked it:** _TODO_
- **What the check showed:** _TODO_
