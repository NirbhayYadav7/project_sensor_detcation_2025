
from typing import Dict, Tuple
import os
import pandas as pd
import numpy as np
from src.constant import MONGO_DATABASE_NAME, MONGO_COLLECTION_NAME, MONGO_DB_URL
import pickle
import yaml
import boto3
import sys
from pymongo import MongoClient
from src.constant import *
from src.exception import CustomException
from src.logger import logging


class MainUtils:
    def __init__(self):
        pass

    

    def export_collection_as_dataframe(self,collection_name, db_name):
        try:
            mongo_client = MongoClient(MONGO_DB_URL)
            collection = mongo_client[db_name][collection_name]
            df = pd.DataFrame(list(collection.find()))
            logging.info(f"exported collection {collection_name} as dataframe")
            if '_id' in df.columns:
                logging.info(f"dropping column _id")
                df = df.drop(columns=['_id'], axis=1)
            df.replace(to_replace="na", value=np.nan, inplace=True)
            return df
        except Exception as e:
            raise CustomException(e, sys)
        
    def read_yaml_file(self, filename: str) -> dict:
        try:
            with open(filename, "rb") as yaml_file:
                content = yaml.safe_load(yaml_file)
                return content

        except Exception as e:
            raise CustomException(e, sys) from e
        
    @staticmethod #to tell that this function is not related to any class, we can call it directly by using class name
    def save_object(file_path:str, obj:object) -> None:
        try:
            dir_path = os.path.dirname(file_path)
            os.makedirs(dir_path, exist_ok=True)
            with open(file_path, 'wb') as file_obj:
                pickle.dump(obj, file_obj)
            logging.info(f"Object saved successfully at {file_path}")
        except Exception as e:
            raise CustomException(e, sys)

    @staticmethod
    def load_object(file_path:str) -> object:
        try:
            if not os.path.exists(file_path):
                raise CustomException(f"The file: {file_path} does not exist", sys)
            with open(file_path, 'rb') as file_obj:
                obj = pickle.load(file_obj)
            logging.info(f"Object loaded successfully from {file_path}")
            return obj
        except Exception as e:
            raise CustomException(e, sys)