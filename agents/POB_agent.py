import requests
import feedparser
from typing import List

from agents.agent import Agent


class POB_agent(Agent):
    def __init__(self):
        super().__init__()

    def extract_metadata(self, d: feedparser.util.FeedParserDict) -> List[dict]:
        article_list = []

        #these category lists might keep getting bigger
        # unwanted_categories = ['Gear', 'Culture', 'Politics']

        # wanted_categories = ['Science', 'Business']

        for entry in d.entries:
        #     if not entry.category in wanted_categories:
        #         continue
        #     if 'media_keywords' in entry.keys():
        #         if 'Shopping' in entry.media_keywords or 'coupons' in entry.media_keywords:
        #             continue

            meta_data = {
                'title' : entry.title,
                'description': entry.description,
                'link': entry.link
            }

            article_list.append(meta_data)

        return article_list

    def print_filtered_articles(self, article_list: List[dict]) -> None:
        i = 1
        for article in article_list:
            print(i, article['title'], '\n')
            i+=1



    


    