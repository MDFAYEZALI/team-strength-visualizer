# Team Strength Visualizer

A Flask web app that helps teams turn self-assessed skill ratings into a team profile and suggested responsibilities. It averages ratings for creativity, planning, leadership, technical skills and communication, then displays the results in a radar chart. Individual role suggestions use rules based on each team member’s ratings.

## Run locally

Install Python 3.10 or newer. Open a terminal in the folder containing `app.py`, then run these commands on Windows:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m flask --app app run
```

On macOS or Linux:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m flask --app app run
```

Open <http://127.0.0.1:5000>. Internet access is needed to load the styles and Chart.js from their CDNs.

## Try an example

Set the team size to two. Give one member their highest score in Technical and the other their highest score in Planning. Submit the form to see the team averages, a radar chart and suggested roles such as Technical Lead and Planner. The suggestions are based on the ratings entered.

## Project files

- `app.py` contains the Flask route, scoring and role-selection rules.
- `templates/index.html` collects the team members and their ratings.
- `templates/result.html` renders the report and radar chart.

## Update the existing GitHub repository

1. Extract the project ZIP. Open the [existing Team Strength Visualizer repository](https://github.com/MDFAYEZALI/team-strength-visualizer) while signed in as the owner.
2. Compare the repository files with the extracted folder. To update the documentation and setup, upload `README.md`, `requirements.txt`, and `.gitignore` at the repository root. If a README or ignore file already exists, review the changes before replacing it.
3. If the repository is missing any original application files, also upload `app.py` and the `templates` folder, keeping both HTML files inside it. If the GitHub app files are newer, keep those versions and review the README against them.
4. In GitHub, choose **Add file → Upload files** and add the files from inside the extracted project folder. Enter a commit message such as `Document Team Strength Visualizer setup`. Commit to your branch, or create a branch and open a pull request for review.
5. After merging any pull request, check the repository’s default branch and confirm the README renders below the file list.

Uploading the project publishes its source code. A live demo needs a host that runs the Flask backend. GitHub Pages serves static files.

[GitHub’s file upload guide](https://docs.github.com/en/repositories/working-with-files/managing-files/adding-a-file-to-a-repository)
