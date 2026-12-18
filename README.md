# Bank Marketing Prediction

KBTU · Introduction to Machine Learning · Team 20 DreamTeam  
Otemis Almas and Baktygerey Kamshat

## Run locally

On this laptop double-click START_WINDOWS.cmd (uses the local virtual environment or Anaconda). For a clean setup use Python 3.13 in the repository root.

    python -m venv .venv
    .venv\Scripts\activate
    python -m pip install -r requirements.txt
    python -m unittest -v
    streamlit run app.py

On macOS or Linux use source .venv/bin/activate. Keep the terminal open. Use the local URL printed by Streamlit. Local verification used Anaconda Python 3.14.6. No network or CSV is needed for inference after installation.

## Publish and check

1. Sign in at https://github.com/new and create an empty public repository named bank-marketing-team20. Leave README, license and gitignore unchecked.
2. In the provided Git checkout run the commands below after replacing YOUR_ACCOUNT. For a ZIP download, extract it and first run git init -b main, git add . and git commit -m "Bank marketing app".

       git remote add origin https://github.com/YOUR_ACCOUNT/bank-marketing-team20.git
       git push -u origin main

3. At https://share.streamlit.io sign in with GitHub. Select Create app, then deploy a public app from GitHub. Choose YOUR_ACCOUNT/bank-marketing-team20, main, app.py. Under Advanced settings select Python 3.13. Keep requirements.txt, model.joblib and .streamlit/config.toml in the checkout. Click Deploy.
4. Check the logs for build errors. Make sure access is public in sharing settings. Copy the generated streamlit.app URL. Open it signed out in a private window and on a phone using mobile data. Test A, Predict, B, Predict and Reset. Submit the working app URL to the teacher. See https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy

## Inputs and examples

Use fictional data. Numeric bounds follow bank-full.csv. Categories use the exact CSV vocabulary, including unknown where present.

| Field | Meaning | A | B |
|---|---|---|---|
| age | years, 18–95 |41|42|
| job | occupation |management|management|
| marital | marital status |single|married|
| education | education level |secondary|tertiary|
| balance | average yearly balance in euros, −8019 to 102127 |1138|1205|
| default | credit in default |no|no|
| housing | housing loan |no|no|
| loan | personal loan |no|no|
| contact | contact channel |cellular|telephone|
| day | last contact day, 1–31 |31|15|
| month | last contact month |jul|mar|
| campaign | current campaign contacts including latest, 1–63 |18|1|
| pdays | days since earlier campaign, −1 if none, max 871 |−1|188|
| previous | earlier contacts, 0–275 |0|2|
| poutcome | earlier campaign outcome |unknown|success|

These held-out examples were selected for different model outputs. A gives No (20% Yes), B gives Yes (80% Yes). They do not measure accuracy. Use realistic combinations of dates and contact history. The form bounds individual fields independently.

## Architecture and reproduction

app.py caches a trusted local model.joblib. engine.py validates the schema, sets categorical levels before dummy encoding, restores the saved column order and applies the fitted scaler. The app never fits a model. KNN stores transformed training examples and labels in the bundle. Only load trusted joblib files.

The original fitted objects were unavailable. export.py reproduces Team_20_Week3_Modelling (3).ipynb with the original UCI file. To rebuild separately, extract bank.zip from bank+marketing.zip, then run python export.py PATH/TO/bank-full.csv and rerun tests. This overwrites model.joblib. The exporter checks the file hash and compares 50 individual transformations with the batch test matrix.

Remove duration (known after the call), separate y, map yes/no to 1/0 and derive was_contacted_before from pdays != -1. Apply get_dummies(drop_first=True) to job, marital, education, contact, month and poutcome using full dataset levels as in Week 3. Stratified 80/20 split, seed 42. Fit StandardScaler on training age, balance, day, campaign, pdays and previous only. Fit uniform KNN with five neighbors on 36,168 rows and 42 features. Score 9,043 held-out rows.

| Source | Accuracy | Precision | Recall | F1 |
|---|---|---|---|---|
| Week 4 KNN |0.887|0.553|0.197|0.290|
| Rebuilt KNN |0.887|0.553|0.197|0.290|

Agreement at report precision does not prove binary identity. Only KNN was rebuilt. Low recall means most subscribers are missed. The Yes vote fraction changes in steps of 20 percentage points and is not calibrated or guaranteed.

Data credit: S. Moro, P. Rita and P. Cortez, Bank Marketing, UCI Machine Learning Repository, https://doi.org/10.24432/C5K306 (CC BY 4.0). Preprocessing and training as described above. Educational use.
