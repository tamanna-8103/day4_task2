# Day 4 Task 2 - Pandas Exploratory Analysis

## Cleaning Steps
1. Null Values: Name -> 'Unknown' se bhara, Age aur Marks -> Mean se bhara, City -> 'Unknown' se bhara
2. Duplicates: drop_duplicates() se duplicate rows hataye
3. Data Types: Age ko float se handle kiya kyuki mean ke baad decimal aata hai

## Analytics Done
- groupby('Course')['Marks'].mean() - Course wise average marks
- groupby('City')['Marks'].mean() - City wise average marks
- value_counts() - Kaunsa course sabse popular hai
- describe() - Marks ka min, max, mean, std

## Key Insights
- Python students ka average Java se zyada hai
- Ujjain ka average sabse high hai
- Bhopal se sabse zyada students hai

## How to Run
pip install pandas matplotlib
python analysis.py