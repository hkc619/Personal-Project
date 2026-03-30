from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report

import pandas as pd

# load and clean data
def data_cleaning(path):
    spamdata_df = pd.read_csv(path)
    # drop columns
    spamdata_df.drop(['Unnamed: 0', 'Date'], axis=1, inplace=True)
    # intergrate text for Subject and Message
    spamdata_df['Mail'] = spamdata_df['Subject'].fillna("") + " " + spamdata_df['Message'].fillna("")
    spamdata_df.drop(['Message', 'Subject'], axis=1, inplace=True)
    print(spamdata_df.head())
    return spamdata_df

# train
def train():
    df = data_cleaning("../data/enron/enron_spam_data.csv")