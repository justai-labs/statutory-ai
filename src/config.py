# -*- coding: utf-8 -*-
"""
Created on Mon Jan  5 10:33:37 2026

@author: cindy
"""
import pandas as pd
import re
import json   
import random
import time 
import requests

import warnings
warnings.filterwarnings("ignore")

import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client_gpt = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
