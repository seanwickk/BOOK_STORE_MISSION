# Bookstore Inventory Tracker

A Python command-line tool that validates daily bookstore stock transactions and generates an organized inventory report.

## Business Scenario

An independent bookstore manager relies on daily transaction logs to track restocks (`ADD`), sales (`REMOVE`), and catalog lookups (`SEARCH`). Because manual entries often introduce typos, missing numbers, and invalid stock requests, processing raw logs directly can crash the system or corrupt stock counts.

## What It Does

- **Validates** incoming transaction lines for valid commands, exact field counts, positive numeric quantities (1–99), and non-empty fields.
- **Processes** valid entries into custom `Book` objects, updating stock levels and blocking removals that exceed available inventory.
- **Exports & Summarizes** the final inventory sorted alphabetically by genre, flagging titles with 5 or fewer copies left (`[LOW STOCK!]`).

## Findings from Real Run

- **Invalid Entries Blocked:** Safely skipped malformed records—including blank lines, non-numeric quantities (`five`, `N/A`), missing values, lowercase/typo commands (`add`, `ADDD`), truncated lines, and oversized removal requests (`9999`)—without crashing.
- **Low-Stock Alert:** **War and Peace** (*Classic*) dropped to **0 copies in stock** and was flagged for immediate restocking.
- **Top Stock:** *The Adventures of Sherlock Holmes* (140 copies) and *Anna Karenina* (121 copies) finished with the highest inventory levels.

## Key Decisions

- **Class Design:** Modeled each book with `item`, `quantity`, and `category` attributes plus an `is_low_stock()` helper method (`quantity <= 5`), keeping transaction actions separate from book properties.
- **Assumptions:** Book titles are treated as unique regardless of capitalization, and valid batch transactions fall between 1 and 99 units.
- **Search & Big-O:** Used linear search with case-insensitive matching (**$O(n)$** time complexity per lookup), which is fast and lightweight for a single bookstore's catalog.

## How to Run It

From the root directory, run:

```bash
python3 inventory.py
```

## Reflection

- **Input Sanitization:** Learned how stripping whitespace and validating data types upfront prevents `ValueError` and `IndexError` crashes on messy real-world logs.
- **Modular Design:** Splitting validation, searching, processing, and exporting into focused functions made testing edge cases straightforward.
- **Future Improvement:** Swap the $O(n)$ list search for a dictionary keyed by title to achieve $O(1)$ lookups as the catalog scales.
