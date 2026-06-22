# Day 4 — To-Do List v2 with Save/Load

## What I built
Same to-do list as Day 3, but tasks now survive closing the program 
by saving to and loading from a JSON file.

## Concept used
File I/O with open()/with, json.dump() and json.load(), 
os.path.exists() to check the file before reading it.

## Why this and not the alternative
JSON instead of plain text because Python can convert a list to 
JSON and back in one line, instead of manually splitting and 
joining text lines.

## What broke
Called tasks = load_tasks() before defining the load_tasks function 
— got a NameError. Fixed by moving function definitions above where 
they get called. Also forgot .gitignore at first and almost 
committed tasks.json — generated data, not code.

## What I'd do differently
Set up .gitignore as the very first step next time, right after 
git init, before writing any code.