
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

## Running 
If you use Python virtual environment, you can set up the one from a file in environments directory.
If you don't work with virtual environments or do not want to, you can use Docker image.

### Virtual environment 

The virtual environment uses Python >=3.10 with the libraries:`pandas`, `numpy`, `jupyter`, `matplotlib`, `tabulate` and `scikit-learn`.

1. Create an identical environment

   - using conda 
       - (creates an environment named 'sklearn'):
       `conda env create -f environment.yml`
       - activate the environment:
       `conda activate sklearn`
   OR
   - using pip:
     `pip install -r requirements.txt`

2. Run the notebook.

  `jupyter lab notebook/kaggle-titanic-kood-task.ipynb`

### Docker
Run a script:
- on Windows:    `docker_run.bat`
- on Linux:      `docker_run.sh`
    
- If you use WSL on Windows 11, you can encounter the error "UtilAcceptVsock:250: accept4 failed 110" (I did :) ).
In this case run 
  - `pre_docker_run_4WSL_win11.sh`
   and then
  - `docker_run.sh`
    
If it is needed, give give execute permissions to the scripts:
- `chmod +x pre_docker_run_4WSL_win11.sh`
- `chmod +x docker_run.sh`

After the container runs, the script will show url to open jupyter in your browser. 
If it will not, in another terminal run `docker exec c-titanic jupyter server list`.

In jupyter on the left side you will see files list.
You can find the notebook `kaggle-titanic-kood-task.ipynb` in `notebook` directory.

## Author

Olena Budarahina ([obudarah](https://01.kood.tech/git/obudarah))