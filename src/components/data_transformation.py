import sys
import os
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from imblearn.combine import SMOTETomek
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import RobustScaler, FunctionTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import  StandardScaler

from src.constant import *
from src.exception import CustomException
from src.logger import logging
from src.utils import MainUtils
from dataclasses import dataclass

@dataclass #no need to write __init__ method, it will be created automatically due to @dataclass
class DataTransformationConfig:
    preprocessor_object_file_path=os.path.join( 'artifact_dir', 'preprocessor.pkl' )

class DataTransformation:
    def __init__(self , feature_store_file_path):
        self.feature_store_file_path = feature_store_file_path
        self.data_transformation_config = DataTransformationConfig()
        self.main_utils = MainUtils()

    def get_data(feature_store_file_path:str) -> pd.DataFrame:
        """This function returns dataframe for the given feature store file path"""
        try:
            df = pd.read_csv(feature_store_file_path)
            df.rename(columns={"Good/Bad": 'TARGET_COLUMN'}, inplace=True)
            logging.info(f"Dataframe is read successfully from {feature_store_file_path}")
            return df
        except Exception as e:
            raise CustomException(e, sys)
        
    def get_data_transformer_object(self) -> Pipeline:
        """
        This function is responsible for data transformation
        """
        try:
            logging.info("Data transformation started")
            # Define the preprocessing steps for numerical features
            preprocessor = Pipeline(steps=[
                ('imputer', SimpleImputer(strategy='constant', fill_value=0)),
                ('scaler', RobustScaler())
            ])
            logging.info("Numerical pipeline created successfully")
            return preprocessor
        except Exception as e:
            raise CustomException(e, sys)

    def initiate_data_transformation(self):
        try:
            dataframe = self.get_data(feature_store_file_path=self.feature_store_file_path)
           
            
            
            X = dataframe.drop(columns= 'TARGET_COLUMN')
            y = np.where(dataframe['TARGET_COLUMN']==-1,0, 1)  #replacing the -1 with 0 and for any value replace it 1, for model training
            
            
            X_train, X_test, y_train, y_test = train_test_split(X,y, test_size = 0.2 )



             #preprocessing object

            preprocessor = self.get_data_transformer_object()

            X_train_scaled =  preprocessor.fit_transform(X_train)
            X_test_scaled  =  preprocessor.transform(X_test)

            smt = SMOTETomek(sample_strategy='minority', random_state=42)
            X_train, y_train = smt.fit_resample(X_train, y_train)
            X_test, y_test = smt.fit_resample(X_test, y_test)

            

            train_arr = np.c_[X_train_scaled, np.array(y_train) ] #np.c_ is used to concatenate two numpy arrays
            test_arr = np.c_[ X_test_scaled, np.array(y_test) ]

            preprocessor_path = self.data_transformation_config.preprocessor_object_file_path
            os.makedirs(os.path.dirname(preprocessor_path), exist_ok= True)
            self.utils.save_object( file_path= preprocessor_path,
                        obj= preprocessor)

            return (train_arr, test_arr, preprocessor_path)
        

        except Exception as e:
            raise CustomException(e, sys) from e