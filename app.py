from flask import Flask, render_template, jsonify, request, send_file
from src.exception import CustomException
from src.logger import logging as lg
import os,sys
from src.pipline.train_pipeline import TraininingPipeline
from src.pipline.predict_pipeline import PredictionPipeline

app = Flask(__name__)

@app.route("/")
def home():

    lg.info("Welcome to my application func called")

    return "Welcome to my application"
    






if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug= True)