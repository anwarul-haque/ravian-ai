from fastapi import FastAPI,WebSocket 
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware import Middleware
from routers import ravian_routes,chat_routes
import openai
import os
from dotenv import load_dotenv, find_dotenv

_ = load_dotenv(find_dotenv()) # read local .env file
openai.api_key = os.environ['OPENAI_API_KEY']
# openai.log='debug'



middleware = [Middleware(CORSMiddleware, allow_origins=['*'],allow_credentials=True, allow_methods=['*'], allow_headers=['*'], )]


app = FastAPI(middleware=middleware)
app.autogen_chat = {}
# app.include_router(ravian_routes.router)
app.include_router(chat_routes.router)
