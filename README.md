Week 1 Assessment: Python and Data Engineering
================================================

HR data analysis using Python, NumPy, Pandas and Matplotlib, delivered in a Git repository.

SETUP
-----
1. Clone the repository:
   git clone https://github.com/Harthikeswar/week1-assessment.git
   cd week1-assessment

2. Create and activate a virtual environment:
   python -m venv venv
   venv\Scripts\activate          (Mac/Linux: source venv/bin/activate)

3. Install the dependencies:
   pip install -r requirements.txt

4. Create a .env file in the project root (it is ignored by Git):
   API_KEY=your_key_here(hidden)

5. Run the scripts:
   python src/Task_1.py
   python src/Task_2.py
   python src/Task_3.py >>> nbconvert
   python src/Task_3.ipynb
   python src/Task_3.py >>> nbconvert

7. Open the notebook:
   jupyter notebook notebooks/Task_3.ipynb

FOLDER STRUCTURE
----------------
data/       employees.csv, departments.csv, generated JSON and CSV files and more.....
notebooks/  Task_3.ipynb, Task_3.py- nbconvert
reports/    chart PNG files, few bash screenshots
src/        Python scripts and the notebook exported with nbconvert

SUMMARY OF FINDINGS
-------------------
1. The company has 8 employees across 4 departments, plus Marketing, which has a budget but no employees.
2. Five employees earn above 50,000.
3. IT has the largest headcount (3) and one of the highest average salaries.
4. Chennai has the most employees (4), followed by Bangalore and Mumbai (2 each).
5. Karthik in Finance has the highest salary (90,000) and Arun in Sales the lowest (30,000).

DECISIONS
---------
- Paths are built from the script location with pathlib, so the scripts run from any folder.
- The API key is kept in .env and never printed or committed.
- Missing salaries were filled with the median, and duplicate rows were dropped.
