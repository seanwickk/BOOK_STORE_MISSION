# Bookstore Inventory Tracker

A Python command-line tool that validates, processes, and exports daily bookstore stock transactions into a clean, structured JSON inventory report.

## Business Scenario

An independent bookstore manager receives daily inventory logs (`bookstore_transactions.txt`) tracking book restocks (`ADD`), customer purchases (`REMOVE`), and catalog lookups (`SEARCH`). Because these logs are generated from multiple registers and manual entries, the raw file contains typos, blank lines, missing numbers, and impossible removal requests. Without automated validation, corrupted entries would crash the store's tracking system or create inaccurate stock counts, leading to missed reorders or overselling out-of-stock titles.

## What It Does

This script automates the end-to-end inventory pipeline:
1. **Reads** raw transaction lines from `data/bookstore_transactions.txt`.
2. **Validates** every line against formatting rules—checking for valid commands (`ADD`, `REMOVE`, `SEARCH`), exact field counts, positive numeric quantities (1–99), and non-empty titles or categories.
3. **Processes** valid transactions into an in-memory collection of custom `Book` objects, dynamically updating stock levels, blocking removals that exceed available stock, and logging search queries.
4. **Reports & Exports** the final inventory sorted alphabetically by genre (`category`), printing a console summary with `[LOW STOCK!]` alerts for titles at 5 copies or fewer and saving the structured data to `inventory.json`.

## Findings from Real Run

Processing the store's batch transaction file (`bookstore_transactions.txt`) yielded the following insights:
- **Corrupted & Invalid Lines Caught:** The validator intercepted and safely skipped malformed lines rather than crashing—including empty lines, non-numeric quantities (`ADD,Little Women,five,Classic` and `ADD,Great Expectations,N/A,Classic`), missing quantities (`ADD,Moby-Dick,,Adventure`), unknown/lowercase commands (`add,Dracula,5,Gothic` and `ADDD,War and Peace,5,Classic`), truncated lines (`REMOVE,Emma`), extra fields, and oversized quantities (`REMOVE,Alice's Adventures in Wonderland,9999`).
- **Stock Protection:** The transaction processor blocked multiple `REMOVE` requests for nonexistent titles and prevented negative inventory counts when removal quantities exceeded current stock.
- **Low-Stock Alert:** **War and Peace** (`Classic`) dropped to **0 copies in stock** by the end of the batch run and was automatically flagged for immediate restocking (`[LOW STOCK!]`).
- **Top Stocked Categories:** *Classic* and *Gothic* titles accounted for the highest remaining inventory volume, led by *The Adventures of Sherlock Holmes* (140 copies) and *Anna Karenina* (121 copies).

## Key Decisions

- **Class Design (`Book` / `Book_Smart`):** Each item in inventory is modeled as an object with three attributes: `item` (title), `quantity` (integer stock count), and `category` (genre), alongside an `is_low_stock()` helper method (`quantity <= 5`). Transaction commands (`ADD`, `REMOVE`) were excluded from the class attributes because actions describe events rather than properties of a physical book.
- **Main Assumption:** Book titles are treated as unique identifiers across the store regardless of capitalization (handled via case-insensitive `.lower()` matching), and individual batch transactions are assumed to be between 1 and 99 units.
- **Search Approach & Big-O:** Inventory lookups use a linear search (`find_item`) that iterates through the list of objects until a case-insensitive title match is found. This runs in **$O(n)$** time complexity per lookup (where $n$ is the number of unique titles in inventory), which is fast and memory-efficient for an independent bookstore catalog.

## How to Run It

From the root directory of the repository, run:

```bash
python3 analysis/inventory.py
```

The script will print skipped-line warnings, search results, and the sorted inventory summary to the terminal, and output `inventory.json` in the project directory.

## Reflection

- **Defensive Validation:** Working with messy real-world text data showed how easily missing fields, trailing whitespace, or non-numeric strings can trigger `ValueError` or `IndexError` crashes if inputs aren't sanitized upfront.
- **Separation of Concerns:** Breaking the workflow into dedicated functions (`read_batch_file`, `validate_line`, `find_item`, `process_transactions`, `print_summary`, and `export_to_json`) made debugging and testing individual edge cases much cleaner.
- **Future Improvements:** As the store's catalog grows, I would replace the $O(n)$ list-based `find_item` lookup with a Python dictionary keyed by lowercase title for $O(1)$ average-time lookups, and add timestamped error logging to a separate audit file.

For full details on testing, edge cases, and design trade-offs, see [`analysis/REFLECTION.md`](analysis/REFLECTION.md).
