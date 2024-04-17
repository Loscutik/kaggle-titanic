
# Kaggle-titanic

## Task's description

The goal is to achieve at least  0.79 of accuracy in Kaggle competition [Titanic - Machine Learning from Disaster](https://www.kaggle.com/competitions/titanic).
The competition is simple: use machine learning to create a model that predicts which passengers survived the Titanic shipwreck. 

## Links
[my scores](https://www.kaggle.com/competitions/titanic/leaderboard?search=obudarahina) (0.79665)

[audit](https://github.com/01-edu/public/tree/master/subjects/ai/kaggle-titanic/audit)


## Files Description

```
project
│   README.md
|   username.txt
|
└───environments
    │   environment.yml
    │   requirements.txt
│
└───data
│   │   train.csv
│   |   test.csv
|   |   gender_submission.csv
│
└───notebook
│   │   kaggle-titanic-kood-task.ipynb
|   |   kaggle-titanic-kood-task.html
|
|───scripts
│
```

- README.md - this file.
- username.txt contains the username on https://www.kaggle.com/
- environments folder contains the files to create python environment with the libraries which will be needed for the task.
- data folder contains the data files.
- kaggle-titanic-kood-task.ipynb is the jupyter notebook  which consists the exploratory data analysis and creating a model to predict the surviving.
- kaggle-titanic-kood-task.html is html-copy of the kaggle-titanic-kood-task.ipynb file, in case you don't want to install jupyter notebook.

## Virtual environment 

The virtual environment uses Python v3.12.2 with the libraries:`pandas`, `numpy`, `jupyter`, `matplotlib`, `tabulate` and `scikit-learn`.

To  create an identical environment

- usinf conda (creates an environment named 'sklearn'):
`conda env create -f environment.yml`

- using pip:
`pip install -r requirements.txt`

run the notebook:
`jupyter lab kaggle-titanic-kood-task.ipynb`

## Author

Olena Budarahina ([obudah](https://01.kood.tech/git/obudarah))