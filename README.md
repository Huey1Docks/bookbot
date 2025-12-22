# BookBot

A Node.js application that analyzes text files (books) and provides basic statistics such as character counts and word frequencies.

## Features

- Counts total characters in the provided text file
- Calculates frequency of each character
- Identifies unique alphabetic words (case-insensitive)
- Sorts words by their frequency in descending order

## Installation

Ensure you have Node.js installed on your system. You can download it from [nodejs.org](https://nodejs.org/).

## Usage

Run the application from the command line by providing the path to a text file:

```
node main.js <file-path>
```

### Example

```
node main.js ./books/mobydick.txt
```

This will analyze the `mobydick.txt` file and display the statistics.

## Output

The program outputs:

- The path of the analyzed book
- Total character count (displayed as "total words")
- Character frequency counts for single characters
- The total number of unique alphabetic words

## Project Structure

- `main.js`: Main entry point that reads the file and orchestrates the analysis
- `stats.js`: Contains functions for counting unique strings and sorting them
- `books/`: Directory containing sample book text files
- `frankenstein.txt`: Additional sample book file

## Requirements

- Node.js

