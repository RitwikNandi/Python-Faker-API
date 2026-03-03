from fastapi import FastAPI
from pydantic import BaseModel
from faker import Faker
from typing import Dict
import random
import uuid

api = FastAPI()
fake = Faker()

class Article(BaseModel):
 id:uuid.UUID
 name:str
 title:str
 author:str
 views:int
 published:str

def generate_article():
 return{
  "id": uuid.uuid4(),
  "name": fake.word(),
  "title": fake.sentence(nb_words=6),
  "author": fake.name(),
  "views": random.randint(100, 10000),
  "published": fake.date(),
 }

@api.get("/articles", response_model=Dict[str, Article])
def get_articles(count:int = 5):
 count = min(count, 100)  # hard cap
 articles={}

 for i in range(random.randint(1, count)):
  key = f"article_{i+1}"
  articles[key] = generate_article()

 return articles

@api.get("/article/{article_id}")
def get_article(article_id: int):
 return generate_article()