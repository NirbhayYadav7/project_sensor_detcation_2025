import sys
import os
import numpy as np
import pandas as pd
from pymongo import MongoClient
from src.constant import MONGO_DATABASE_NAME, MONGO_COLLECTION_NAME
from zipfile import Path
from src.constant import *
from src.exception import CustomException
from src.logger import logging
from src.utils import MainUtils
from dataclasses import dataclass

@dataclass #no need to write __init__ method, it will be created automatically due to @dataclass.
class DataIngestionConfig:
    feature_store_file_path : str= os.path.join('artifacts', 'data.csv') #str is used to tell that this variable is of type string
    train_file_path : str= os.path.join('artifacts', 'train.csv')
    test_file_path :str = os.path.join('artifacts', 'test.csv')


class DataIngestion:
    def __init__(self):
        self.data_ingestion_config = DataIngestionConfig() #we are creating object of DataIngestionConfig class and storing it in self.data_ingestion_config
        self.main_utils = MainUtils()


    def initiate_data_ingestion(self):
        logging.info("Entered the data ingestion method or component")
        try:
            df : pd.DataFrame  = self.main_utils.export_collection_as_dataframe(db_name=MONGO_DATABASE_NAME, collection_name=MONGO_COLLECTION_NAME)
            logging.info("Exported data from mongodb database as dataframe")

            os.makedirs(os.path.dirname(self.data_ingestion_config.feature_store_file_path), exist_ok=True)
            df.to_csv(self.data_ingestion_config.feature_store_file_path, index=False, header=True)
            logging.info(f"Saved feature store data at path: {self.data_ingestion_config.feature}_store_file_path")

            train_set, test_set = self.split_data_as_train_test(df, test_size=0.2, random_state=42)
            logging.info("Split the data into train and test set")

            train_set.to_csv(self.data_ingestion_config.train_file_path, index=False, header=True)

            test_set.to_csv(self.data_ingestion_config.test_file_path, index=False, header=True)

            logging.info(f"Saved train test data at path: {self.data_ingestion_config.train_file_path} and {self.data_ingestion_config.test_file_path}")

            logging.info("Data ingestion is completed")
            return (
                self.data_ingestion_config.train_file_path,
                self.data_ingestion_config.test_file_path #this fun returns tuple (train_file_path, test_file_path ) 
                #this return value then call in pipline.py file in initiate_data_ingestion method
            )
        except Exception as e:
            raise CustomException(e, sys)
        
                            





    